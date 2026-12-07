"""Planck PR4 CMB lensing likelihood (NPIPE, Carron et al. 2022), version marginalised over the CMB spectra
(files ..._PS1_CMBmarged of the carronj/planck_PR4_lensing repository), re-implemented without cobaya:
band = W·D + W_delta·D - fid_corr, D_L = [L(L+1)]² C_L^φφ / 2π ; Gaussian χ² on 9 bins (8 ≤ L ≤ 400)."""
import numpy as np, os
DIR=os.environ.get('PR4_DIR',os.path.join(os.path.dirname(os.path.abspath(__file__)),'data_pr4')); R=DIR+'/pp_consext8_npipe_smicaed_TiPi_jTP_pre30T_kfilt_rdn0cov_PS1'
_hat=np.loadtxt(R+'_bandpowers.dat')[:,4]
_cov=np.loadtxt(R+'_CMBmarged_cov.dat'); _icov=np.linalg.inv(_cov)
_fc=np.loadtxt(R+'_CMBmarged_lensing_fiducial_correction.dat')[:,1]
def _win(d):
    W=np.zeros((9,2501))
    for b in range(9):
        w=np.loadtxt(f'{d}/window{b+1}.dat'); W[b,w[:,0].astype(int)]=w[:,1]
    return W
_W=_win(R+'_window'); _Wd=_win(R+'_CMBmarged_lens_delta_window')
def chi2_from_class(cl):
    """cl : tableau CLASS *_cl_lensed.dat (col 0 = l, col 5 = l(l+1)C^φφ/2π)."""
    L=cl[:,0].astype(int); D=np.zeros(2501); m=L<=2500; D[L[m]]=cl[m,5]*L[m]*(L[m]+1.)
    band=_W@D+_Wd@D-_fc; r=band-_hat
    return float(r@_icov@r)
