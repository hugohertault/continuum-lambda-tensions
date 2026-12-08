"""Full Planck likelihood: CLASS (patched) + Planck PR4 (NPIPE) CamSpec TTTEEE high-ℓ (Rosenberg et al. 2022)
+ Planck 2018 low-ℓ TT (Commander, Gaussianised) + τ prior + Planck PR4 lensing + DESI DR2 BAO + Pantheon+ (M marginalised).

The two Planck likelihoods are the official cobaya implementations (cobaya >= 3.6; data installed with
`cobaya-install planck_NPIPE_highl_CamSpec.TTTEEE planck_2018_lowl.TT -p $COBAYA_PACKAGES`), called directly on the
lensed CLASS spectra. CamSpec nuisance parameters (A_planck, power-law foreground residuals amp/n at 143, 217,
143x217, calTE, calEE) are profiled at each cosmology by bounded least squares with their official priors
(A_planck ~ N(1, 0.0025), calTE, calEE ~ N(1, 0.01), amp in [0, 50], n in [0, 5]). The low-ℓ TT likelihood shares
A_planck. The low-ℓ EE likelihood is replaced by the same τ prior as the other likelihood levels (τ = 0.0544 ± 0.0073).
Env: COBAYA_PACKAGES (default /tmp/cpk), CLASS_EXE, LENS (default 1), NONLIN (HMcode, default 0).
"""
import sys, os, subprocess, tempfile, re, numpy as np
from scipy.linalg import cholesky, solve_triangular
from scipy.optimize import least_squares
import pandas as pd
CLASS=os.environ.get('CLASS_EXE','/tmp/class_public/class')
PK=os.environ.get('COBAYA_PACKAGES','/tmp/cpk')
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
l_max_scalars = 2600
P_k_max_h/Mpc = 1
write_background = yes
background_verbose = 1
thermodynamics_verbose = 1
fourier_verbose = 1
root = {root}
"""
if os.environ.get('NONLIN','0')=='1': BASE=BASE.replace('P_k_max_h/Mpc = 1\n','P_k_max_h/Mpc = 1\nnon_linear = hmcode\n')

# ---- Planck likelihoods (official cobaya classes)
from cobaya.likelihoods.planck_NPIPE_highl_CamSpec.TTTEEE import TTTEEE as _CS
from cobaya.likelihoods.planck_2018_lowl.TT import TT as _LOWL
CS=_CS({'packages_path':PK}); LOWL=_LOWL({'packages_path':PK})
_U=cholesky(CS.covinv.astype(np.float64),lower=False)   # covinv = U^T U  ->  χ² = |U δ|²
del CS.covinv
NUIS=['A_planck','amp_143','amp_217','amp_143x217','n_143','n_217','n_143x217','calTE','calEE']
X0=np.array([1.,10.,20.,10.,1.,1.,1.,1.,1.])
LO=np.array([0.9,0.,0.,0.,0.,0.,0.,0.9,0.9]); HI=np.array([1.1,50.,50.,50.,5.,5.,5.,1.1,1.1])
LOFF=200.   # constant offset so that the low-ℓ χ² enters the least squares as sqrt(χ²+LOFF)
GPRI={0:(1.,0.0025),7:(1.,0.01),8:(1.,0.01)}
FIX=dict(use_fg_residual_model=0,cal0=1,cal2=1,amp_100=0,n_100=1)
def _pars(x):
    d=dict(FIX); d.update(zip(NUIS,x)); return d
def _resid(x,CT,CTE,CEE):
    dp=_pars(x); cals=CS.get_cals(dp); fg=CS.get_foregrounds(dp)
    dv=CS.data_vector.copy(); ix=0
    for i,(cal,nn) in enumerate(zip(cals,CS.used_sizes)):
        if nn>0:
            if i<=3: dv[ix:ix+nn]-=(CT[CS.ell_ranges[i]]+fg[i][CS.ell_ranges[i]])/cal
            elif i==4: dv[ix:ix+nn]-=CTE[CS.ell_ranges[i]]/cal
            else: dv[ix:ix+nn]-=CEE[CS.ell_ranges[i]]/cal
            ix+=nn
    r=_U@dv
    lo=-2*LOWL.log_likelihood(CT,calib=x[0])
    pri=[(x[k]-mu)/s for k,(mu,s) in GPRI.items()]
    return np.concatenate([r,[np.sqrt(max(lo+LOFF,0.)) if np.isfinite(lo) else 1e5],pri])
_last=[X0.copy()]
def planck_chi2(CT,CTE,CEE):
    """CT, CTE, CEE: D_ℓ in μK², index = ℓ. Returns (χ²_highl, χ²_lowlTT, χ²_nuisance priors, best nuisances)."""
    x0=np.clip(_last[0],LO+1e-6,HI-1e-6)
    r=least_squares(_resid,x0,args=(CT,CTE,CEE),bounds=(LO,HI),x_scale=np.array([0.0025,2,2,2,0.2,0.2,0.2,0.01,0.01]),
                    diff_step=1e-3,xtol=1e-6,ftol=1e-7,max_nfev=200)
    x=r.x; _last[0]=x
    res=_resid(x,CT,CTE,CEE); nh=_U.shape[0]
    return float(res[:nh]@res[:nh]), float(res[nh]**2-LOFF), float(res[nh+1:]@res[nh+1:]), x

def run_class(p, extra=''):
    os.makedirs('/tmp/fit',exist_ok=True)
    with tempfile.TemporaryDirectory(dir='/tmp/fit') as td:
        root=td+'/r_'
        ini=BASE.format(ob=p[1],oc=p[2],th=p[0],las=p[3],ns=p[4],tau=p[5],root=root)+extra
        open(td+'/x.ini','w').write(ini)
        r=subprocess.run([CLASS,td+'/x.ini'],capture_output=True,text=True,timeout=300)
        log=r.stdout+r.stderr
        if 'rror' in log or r.returncode!=0: return None
        cl=np.loadtxt(root+'00_cl_lensed.dat'); bg=np.loadtxt(root+'00_background.dat')
    rd=float(re.findall(r'baryon drag stops.*?sound horizon rs = ([\d.]+)',log,re.S)[0])
    s8=float(re.findall(r'sigma8=([\d.]+) for baryons\+cdm',log)[0])
    return cl,bg,rd,s8

def chi2(p, mim=None, sh0es=False, ret=False, extra=''):
    out=run_class(p,extra)
    if out is None: return 1e10
    cl,bg,rd,s8=out
    ell=cl[:,0].astype(int); f=T0**2; N=ell.max()+1
    CT=np.zeros(N); CTE=np.zeros(N); CEE=np.zeros(N)
    CT[ell]=cl[:,1]*f; CEE[ell]=cl[:,2]*f; CTE[ell]=cl[:,3]*f
    c_hi,c_lo,c_nui,xn=planck_chi2(CT,CTE,CEE)
    c_cmb=c_hi+c_lo+c_nui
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
    if os.environ.get('LENS','1')=='1': c+=c_lens
    if ret: return dict(chi2=c,lens=c_lens,cmb=c_cmb,camspec=c_hi,lowlTT=c_lo,nuis_prior=c_nui,tau=c_tau,bao=c_bao,sn=c_sn,
                        H0=100*h,sigma8=s8,S8=s8*np.sqrt((p[1]+p[2]+0.000645)/h**2/0.3),rd=rd,A_planck=float(xn[0]))
    return c if np.isfinite(c) else 1e10

if __name__=='__main__':
    import time
    p0=[1.04190,0.02237,0.1200,3.044,0.9649,0.0544]
    t=time.time(); print(chi2(p0,ret=True), time.time()-t)
    t=time.time(); print(chi2(p0,ret=True,extra="varying_fundamental_constants = instantaneous\nvarying_transition_redshift = 0\nvarying_me = 1.005\n"), time.time()-t)
