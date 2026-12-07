"""Lensing SPT-3G D1 (Omori, Wu et al. 2026), estimateur GMV, variante « withcmb » (à combiner avec un CMB primaire),
réimplémenté depuis SouthPoleTelescope/spt_candl_data (SPT3G_D1_KK_v0/GMV) sans candl/jax :
  modèle = R(nuis) · (W^T C_L^κκ) + Σ_{κκ,TT,TE,EE} M_s^T X_s − fid      (X_TT.. = D_l μK², X_κκ = C_L^κκ)
  - R : émulateur GP Matérn-5/2 des systématiques (17 bins), réévalué exactement en numpy.
  - Tcal_lens = Tcal et Pcal_lens = Ecal de SPT-3G primaire (comme la config cobaya officielle) ; faisceaux et β_pol fixés.
  - Amplitudes d'avant-plans (Atsz, Acib150, Acib220, Arad90, Arad150) : priors gaussiens officiels, marginalisés
    analytiquement (linéarisation de R, ajout de J Σ J^T à la covariance).
  - Covariance noCMBmarg avec correction de Hartlap (N_sims = 498)."""
import numpy as np, os
D=os.environ.get('SPTKK_DIR',os.path.join(os.path.dirname(os.path.abspath(__file__)),'data_spt3g_kk'))
_bdp=np.loadtxt(D+'/SPT3G_D1_KK_GMV_bdp.txt'); NB=len(_bdp)
_cov=np.loadtxt(D+'/SPT3G_D1_KK_GMV_cov_noCMBmarg.txt'); HART=(498-NB-2)/(498-1.)
_W=np.loadtxt(D+'/windows/kk_window_functions.txt')        # L=0..4000, 17 colonnes
_WL=_W[:,0].astype(int); _W=_W[:,1:]
# matrices M : colonnes L, TT, TE, EE, BB, kk ; L = 0..3500
_Mf=[np.loadtxt(f'{D}/linear_corrections/window_{b}.txt') for b in range(NB)]
_ML=_Mf[0][:,0].astype(int)
_M={s:np.stack([m[:,1+i] for m in _Mf],axis=1) for i,s in enumerate(['TT','TE','EE','BB','kk'])}
LMAXS={'TT':3500,'TE':3000,'EE':3000,'kk':3500}
for s,lm in LMAXS.items(): _M[s][_ML>lm]=0.; _M[s][_ML<2]=0.
_fid=np.loadtxt(D+'/linear_corrections/fiducial_correction.txt')   # colonnes TT,TE,EE,BB,kk
_fidsum=_fid[:,0]+_fid[:,1]+_fid[:,2]+_fid[:,4]
# émulateur
_e=np.load(D+'/emulator/emul_deb_qmv_v4.npz'); _xm=_e['x_scaler_mean']; _xs=_e['x_scaler_scale']
def _m52(A,B,l,v):
    r=np.sqrt((((A[:,None,:]-B[None,:,:])/l)**2).sum(-1)); s=np.sqrt(5)*r; return v*(1+s+s*s/3)*np.exp(-s)
_GP=[]
for i in range(int(_e['n_models'])):
    X=_e[f'X{i}']; y=_e[f'y{i}'][:,0]; l=_e[f'len{i}']; v=float(_e[f'var{i}']); n=float(_e[f'noise{i}'])
    _GP.append((X,np.linalg.solve(_m52(X,X,l,v)+n**2*np.eye(len(X)),y),l,v,float(_e[f'y{i}_scaler_mean'][0]),float(_e[f'y{i}_scaler_scale'][0])))
def R(x):
    xs=(np.atleast_2d(x)-_xm)/_xs
    return np.array([(_m52(xs,X,l,v)@a)[0]*ys+ym for X,a,l,v,ym,ys in _GP])
FIX=dict(beam=[0,0,0,0],bpol=[0.5356272497452096,0.6853218816169580,0.6580057999530474])
FG_MU=np.array([0.9782,0.9732,0.9998,0.963,0.9502]); FG_SIG=np.array([0.0223,0.0027,0.0024,0.0084,0.018])
def _x(T,E,fg): return np.concatenate([[T,E],FIX['beam'],FIX['bpol'],fg])
def chi2(Dl,Ckk,Tcal=1.0,Ecal=1.0):
    """Dl : dict 'tt','te','ee' (D_l μK², indexés par l) ; Ckk : C_L^κκ indexé par L (au moins 0..4000)."""
    th=_W.T@Ckk[_WL]
    corr=-_fidsum+_M['kk'].T@Ckk[_ML]
    for s in ['TT','TE','EE']: corr=corr+_M[s].T@Dl[s.lower()][_ML]
    r0=R(_x(Tcal,Ecal,FG_MU)); J=np.zeros((NB,5))
    for k in range(5):
        fg=FG_MU.copy(); fg[k]+=FG_SIG[k]; J[:,k]=(R(_x(Tcal,Ecal,fg))-r0)*th   # dérivée × σ
    C=_cov+J@J.T; icov=np.linalg.inv(C)*HART
    res=_bdp-(r0*th+corr)
    return float(res@icov@res)
