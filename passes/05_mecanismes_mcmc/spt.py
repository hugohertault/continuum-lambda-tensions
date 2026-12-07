"""SPT-3G D1 T&E « SPTlite » (Camphuis et al. 2025), avant-plans marginalisés, réimplémenté depuis le dépôt
SouthPoleTelescope/spt_candl_data sans candl/jax. Modèle : D_l théorie -> + correction d'aberration
(-AC·l·dC_l/dl, AC = -0.0004826) -> binning par fenêtres -> division par Tcal^2, Tcal^2·Ecal, Tcal^2·Ecal^2.
Tcal ~ N(1, 0.0036), Ecal libre : profilés. Le prior tau du fichier n'est PAS appliqué (déjà dans notre τ)."""
import numpy as np, os
from scipy.optimize import minimize
DIR=os.environ.get('SPT_DIR',os.path.join(os.path.dirname(os.path.abspath(__file__)),'data_spt3g'))
_bdp=np.loadtxt(DIR+'/SPT3G_D1_TnE_lite_bdp.txt'); _icov=np.linalg.inv(np.loadtxt(DIR+'/SPT3G_D1_TnE_lite_cov.txt'))
_W={}
for k in ['TT','TE','EE']:
    w=np.loadtxt(f'{DIR}/windows/{k}_lxl_window_functions.txt'); _W[k]=(w[:,0].astype(int),w[:,1:])
NB={'TT':52,'TE':72,'EE':72}; AC=-0.0004826
def chi2(Dl,ret_cal=False):
    """Dl : dict 'tt','te','ee' -> tableaux indexés par l (D_l en muK^2), couvrant au moins l = 2..4095."""
    parts={}
    for k in ['TT','TE','EE']:
        L,W=_W[k]; D=Dl[k.lower()][L].astype(float); Lf=L.astype(float)
        Cl=D*2*np.pi/(Lf*(Lf+1)); ab=-AC*Lf*np.gradient(Cl,Lf)*Lf*(Lf+1)/(2*np.pi)
        parts[k]=W.T@(D+ab)
        assert len(parts[k])==NB[k]
    def f(x):
        T,E=x
        m=np.concatenate([parts['TT']/T**2,parts['TE']/(T**2*E),parts['EE']/(T**2*E**2)])
        r=_bdp-m; return r@_icov@r+((T-1)/0.0036)**2
    r=minimize(f,[1.0,1.0],method='Nelder-Mead',options=dict(xatol=1e-6,fatol=1e-4))
    return (float(r.fun),float(r.x[0]),float(r.x[1])) if ret_cal else float(r.fun)
