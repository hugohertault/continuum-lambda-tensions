"""Full likelihood: CLASS (patched) + P-ACT (ACT DR6 CMB-only + cut Planck plik-lite) + 2 low-ℓ TT bins + τ prior
+ DESI DR2 BAO + Pantheon+ (M marginalised) [+ SH0ES]; optional SPT-3G D1, PR4 and SPT-3G lensing, HMcode (env LENS, SPT, SPTLENS, NONLIN)."""
import sys, os, subprocess, tempfile, re, numpy as np
sys.path.insert(0,'/tmp/planck-lite-py')
from planck_lite_py import PlanckLitePy
from scipy.linalg import cholesky, solve_triangular
import pandas as pd
CLASS=os.environ.get('CLASS_EXE','/tmp/class_public/class')
LMAX=int(os.environ.get('CL_LMAX','6600'))
PL=PlanckLitePy(data_directory='/tmp/planck-lite-py/data',year=2018,spectra='TTTEEE',use_low_ell_bins=True)
D='/tmp/dl/'
bz=[];bv=[];bq=[]
for l in open(D+'desi_gaussian_bao_ALL_GCcomb_mean.txt'):
    if l.startswith('#'): continue
    z,v,q=l.split(); bz.append(float(z)); bv.append(float(v)); bq.append(q)
bz=np.array(bz); bv=np.array(bv); bq=np.array(bq); bicov=np.linalg.inv(np.loadtxt(D+'desi_gaussian_bao_ALL_GCcomb_cov.txt'))
sn=pd.read_csv(D+'pp.dat',sep=r'\s+'); n=len(sn); cov=np.fromfile(D+'pp.cov',sep=' '); cov=cov[1:].reshape(n,n)
m=(sn.zHD.values>0.01); zs=sn.zHD.values[m]; zh=sn.zHEL.values[m]; mb=sn.m_b_corr.values[m]
Lc=cholesky(cov[np.ix_(m,m)],lower=True); u=solve_triangular(Lc,np.ones(m.sum()),lower=True); uu=u@u
T0=2.7255e6
BASE="""omega_b = {ob}
omega_cdm = {oc}
100*theta_s = {th}
ln10^{{10}}A_s = {las}
n_s = {ns}
tau_reio = {tau}
N_ur = 2.0328
N_ncdm = 1
m_ncdm = 0.06
output = tCl,pCl,lCl,mPk
lensing = yes
l_max_scalars = {lmax}
P_k_max_h/Mpc = 1
write_background = yes
background_verbose = 1
thermodynamics_verbose = 1
fourier_verbose = 1
root = {root}
"""
if os.environ.get('NONLIN','0')=='1': BASE=BASE.replace('P_k_max_h/Mpc = 1\n','P_k_max_h/Mpc = 1\nnon_linear = hmcode\n')
MIM="""Omega_fld = 1e-12
fluid_equation_of_state = MIM
omega_mim = {om}
zc_mim = {zc}
s_mim = {s}
cs2_fld = 0
use_ppf = no
"""
# ---- Planck plik-lite cut (TT<=1000, TE/EE<=600) as in P-ACT
import scipy.linalg as sla
from scipy.io import FortranFile
def _planck_cut_setup():
    f=FortranFile(PL.cov_file,'r'); C=f.read_reals(dtype=float).reshape((PL.nbin_hi,PL.nbin_hi))
    C=np.tril(C)+np.tril(C,-1).T
    lmaxb=PL.blmax+PL.plmin  # ell max of each hi bin
    keep_tt=np.where(lmaxb[:PL.nbintt_hi]<=1000)[0]
    keep_te=np.where(lmaxb[:PL.nbinte]<=600)[0]
    keep=np.concatenate([keep_tt, PL.nbintt_hi+keep_te, PL.nbintt_hi+PL.nbinte+keep_te])
    Ck=C[np.ix_(keep,keep)]
    return keep, np.linalg.inv(Ck)
_PK,_PINV=_planck_cut_setup()
def planck_cut_chi2(tt,te,ee):
    # reuses the PlanckLitePy binning
    ls=np.arange(len(tt))+2; fac=ls*(ls+1)/(2*np.pi)
    Ctt=tt/fac; Cte=te/fac; Cee=ee/fac
    def binit(C,blmin,blmax,w,plmin,n):
        return np.array([np.sum(C[blmin[i]+plmin-2:blmax[i]+plmin+1-2]*w[blmin[i]:blmax[i]+1]) for i in range(n)])
    btt_lo=binit(Ctt,PL.blmin_TT,PL.blmax_TT,PL.bin_w_TT,PL.plmin_TT,PL.nbintt)
    bte=binit(Cte,PL.blmin,PL.blmax,PL.bin_w,PL.plmin,PL.nbinte)
    bee=binit(Cee,PL.blmin,PL.blmax,PL.bin_w,PL.plmin,PL.nbinee)
    nlo=PL.nbintt_low_ell
    model_hi=np.concatenate([btt_lo[nlo:],bte,bee]); data=PL.X_data
    d_hi=(data[nlo:]-model_hi)[_PK]
    c=d_hi@_PINV@d_hi
    d_lo=data[:nlo]-btt_lo[:nlo]; c+=np.sum(d_lo**2/PL.X_sig[:nlo]**2)
    return c
# ---- ACT DR6 CMB-only (DR6-ACT-lite), A_act ~ N(1,0.0025) (= A_planck), P_act free, profiled
import sacc, warnings
from scipy.optimize import minimize as _min
ACTFILE=os.environ.get('ACT_FILE','/tmp/actdata/v1.0/dr6_data_cmbonly.fits')
def _act_setup():
    with warnings.catch_warnings():
        warnings.simplefilter('ignore'); S=sacc.Sacc.load_fits(ACTFILE)
    meta=[]; cull=[]; imax=0
    for pol,dt in [('tt','cl_00'),('te','cl_0e'),('ee','cl_ee')]:
        for t1,t2 in S.get_tracer_combinations(dt):
            l,mu,ind=S.get_ell_cl(dt,t1,t2,return_ind=True); m=(l>=600)&(l<=6500)
            if not np.all(m): cull.append(ind[~m])
            if np.any(m):
                w=S.get_bandpower_windows(ind[m]); meta.append((pol,ind[m],mu[m],w.weight.T,w.values.astype(int)))
                imax=max(imax,ind.max())
    dv=np.zeros(imax+1)
    for pol,idx,mu,W,ls in meta: dv[idx]=mu
    C=S.covariance.covmat.copy()
    for cu in cull: C[cu,:]=0; C[:,cu]=0; C[cu,cu]=1e10
    return meta,dv,np.linalg.inv(C)
_AM,_ADV,_AINV=_act_setup()
_FID=None
def _load_fid():
    global _FID
    f='/tmp/fit/fid_cl_8600.npy'
    if os.path.exists(f):
        d=np.load(f); _FID={'tt':d[0],'te':d[1],'ee':d[2]}
_load_fid()
def act_chi2(ell,tt,te,ee):
    # here tt=cl*T0^2 (lensed C_l in muK^2); ACT-lite expects D_l = l(l+1)C_l/2pi
    L=np.arange(8700)
    cl={}
    lm=int(ell.max())
    for k,v in (('tt',tt),('te',te),('ee',ee)):
        a=np.zeros(len(L)); a[ell.astype(int)]=v
        if lm<8600:   # extension by a fiducial template (lmax=6600) matched at lm-50
            F=_FID[k]; j=lm-50
            a[lm+1:]=F[lm+1:8700]*(a[j-25:j+25].mean()/F[j-25:j+25].mean())
        cl[k]=a
    def chi(x):
        A,P=x; ps=np.zeros_like(_ADV)
        for pol,idx,mu,W,ls in _AM:
            dat=cl[pol][ls]/(A*A)
            if pol[0]=='e': dat=dat/P
            if pol[1]=='e': dat=dat/P
            ps[idx]=W@dat
        d=_ADV-ps
        return d@_AINV@d+((A-1)/0.0025)**2
    r=_min(chi,[1.0,1.0],method='Nelder-Mead',options=dict(xatol=1e-6,fatol=1e-4))
    return r.fun
def run_class(p, mim=None, extra=''):
    with tempfile.TemporaryDirectory(dir='/tmp/fit') as td:
        root=td+'/r_'
        ini=BASE.format(ob=p[1],oc=p[2],th=p[0],las=p[3],ns=p[4],tau=p[5],root=root,lmax=LMAX)
        if mim is not None and mim[0]!=0: ini+=MIM.format(om=mim[0],zc=mim[1],s=mim[2])
        ini+=extra
        open(td+'/x.ini','w').write(ini)
        r=subprocess.run([CLASS,td+'/x.ini'],capture_output=True,text=True,timeout=300)
        log=r.stdout+r.stderr
        if 'rror' in log or r.returncode!=0: return None
        cl=np.loadtxt(root+'00_cl_lensed.dat'); bg=np.loadtxt(root+'00_background.dat')
    rd=float(re.findall(r'baryon drag stops.*?sound horizon rs = ([\d.]+)',log,re.S)[0])
    s8=float(re.findall(r'sigma8=([\d.]+) for baryons\+cdm',log)[0])
    return cl,bg,rd,s8
def chi2(p, mim=None, sh0es=False, ret=False, extra=''):
    out=run_class(p,mim,extra)
    if out is None: return 1e10
    cl,bg,rd,s8=out
    ell=cl[:,0]; f=T0**2
    # CLASS lensed cl columns: l TT EE TE BB phiphi ...
    tt=cl[:,1]*f; ee=cl[:,2]*f; te=cl[:,3]*f
    c_cmb=planck_cut_chi2(tt,te,ee)+act_chi2(ell,tt,te,ee)
    c_spt=float('nan'); c_sptl=float('nan')
    if os.environ.get('SPT','0')=='1':
        import spt
        L=np.arange(8700); ext={}; lm=int(ell.max())
        for k,v in (('tt',tt),('te',te),('ee',ee)):
            a=np.zeros(len(L)); a[ell.astype(int)]=v
            if lm<8600:
                F=_FID[k]; j=lm-50; a[lm+1:]=F[lm+1:8700]*(a[j-25:j+25].mean()/F[j-25:j+25].mean())
            ext[k]=a
        c_spt,Tc,Ec=spt.chi2(ext,ret_cal=True); c_cmb+=c_spt
        if os.environ.get('SPTLENS','0')=='1':
            import spt_lens
            Lx=np.arange(8700); pp=np.zeros(8700); li=ell.astype(int); pp[li]=cl[:,5]*2*np.pi/(ell*(ell+1.))
            c_sptl=spt_lens.chi2(ext,(Lx*(Lx+1.))**2/4*pp,Tc,Ec)
    c_tau=((p[5]-0.0544)/0.0073)**2
    z=bg[::-1,0]; H=bg[::-1,3]; chi=bg[::-1,4]; h=H[0]*299792.458/100
    DM=np.interp(bz,z,chi); DH=1/np.interp(bz,z,H); DV=(bz*DM**2*DH)**(1/3)
    th=np.where(bq=='DM_over_rs',DM,np.where(bq=='DH_over_rs',DH,DV))/rd
    db=th-bv; c_bao=db@bicov@db
    dl=(1+zh)*np.interp(zs,z,chi); r=solve_triangular(Lc,mb-5*np.log10(dl)-25,lower=True)
    c_sn=(r*r).sum()-(u@r)**2/uu
    c=c_cmb+c_tau+c_bao+c_sn
    if sh0es: c+=((100*h-73.04)/1.04)**2
    try:
        import plens; c_lens=plens.chi2_from_class(cl)
    except Exception: c_lens=float('nan')
    if os.environ.get('LENS','0')=='1': c+=c_lens
    if os.environ.get('SPTLENS','0')=='1': c+=c_sptl
    if ret: return dict(chi2=c,lens=c_lens,spt=c_spt,sptlens=c_sptl,cmb=c_cmb,tau=c_tau,bao=c_bao,sn=c_sn,H0=100*h,sigma8=s8,S8=s8*np.sqrt((p[1]+p[2]+0.000645)/h**2/0.3),rd=rd)
    return c if np.isfinite(c) else 1e10
if __name__=='__main__':
    p0=[1.04190,0.02237,0.1200,3.044,0.9649,0.0544]
    import time; t=time.time(); print(chi2(p0,ret=True), time.time()-t)
    print(chi2(p0,mim=(0.03,5000,0.3),ret=True))
