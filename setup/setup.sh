#!/usr/bin/env bash
# Prepares the reproduction environment.
# The pass-05 scripts use working paths (/tmp/...): this script creates them, so that the calculations are reproduced identically.
# Usage: bash setup/setup.sh        (from the repository root)
set -euo pipefail
REPO=$(cd "$(dirname "$0")/.." && pwd)
P5=$REPO/passes/05_mechanisms_mcmc

echo "== 1. CLASS (main build: varying G, m_e(I), dust creation VCREA)"
if [ ! -x /tmp/class_public/class ]; then
  git clone https://github.com/lesgourg/class_public /tmp/class_public
  git -C /tmp/class_public checkout "$(head -1 $REPO/class/UPSTREAM_COMMIT)"
  git -C /tmp/class_public apply "$REPO/class/class_full.patch"
  make -C /tmp/class_public -j4 class
fi

echo "== 2. CLASS ("MIM" build, mimetic fluid, used only by passes/02_negative_well)"
if [ ! -x /tmp/class_mim/class ]; then
  git clone https://github.com/lesgourg/class_public /tmp/class_mim
  git -C /tmp/class_mim checkout "$(head -1 $REPO/class/UPSTREAM_COMMIT)"
  git -C /tmp/class_mim apply "$REPO/class/class_mim.patch" || echo "  (class_mim.patch: apply by hand if the context differs)"
  make -C /tmp/class_mim -j4 class || true
fi
echo "   -> for pass 02: export CLASS_EXE=/tmp/class_mim/class"

echo "== 3. Public data: DESI DR2 BAO, Pantheon+"
mkdir -p /tmp/dl && cp "$REPO/common/fetch_data.py" /tmp/dl/ && python3 /tmp/dl/fetch_data.py

echo "== 4. Planck plik-lite (planck-lite-py)"
[ -d /tmp/planck-lite-py ] || git clone https://github.com/heatherprince/planck-lite-py /tmp/planck-lite-py

echo "== 5. Working directory and C_l template (P-ACT, extension up to l = 8600)"
mkdir -p /tmp/fit && cp "$P5/templates/fid_cl_8600.npy" /tmp/fit/

echo "== 6. Planck PR4 and SPT-3G D1 lensing (public repositories)"
T=$(mktemp -d)
git clone --depth 1 https://github.com/carronj/planck_PR4_lensing "$T/pr4"
mkdir -p "$P5/data_pr4" && cp -r "$T"/pr4/planckpr4lensing/data_pr4/pp_consext8_npipe_smicaed_TiPi_jTP_pre30T_kfilt_rdn0cov_PS1* "$P5/data_pr4/"
GIT_LFS_SKIP_SMUDGE=1 git clone --depth 1 https://github.com/SouthPoleTelescope/spt_candl_data "$T/spt"
mkdir -p "$P5/data_spt3g" "$P5/data_spt3g_kk"
cp -r "$T"/spt/spt_candl_data/SPT3G_D1_TnE_v0/lite/* "$P5/data_spt3g/"
G="$T"/spt/spt_candl_data/SPT3G_D1_KK_v0/GMV
cp -r "$G"/SPT3G_D1_KK_GMV_bdp.txt "$G"/SPT3G_D1_KK_GMV_cov_noCMBmarg.txt "$G"/emulator "$G"/linear_corrections "$G"/windows "$P5/data_spt3g_kk/"
rm -rf "$T"

echo "== 7. ACT DR6 CMB-only (to be downloaded by hand from NASA LAMBDA)"
if [ ! -f /tmp/actdata/v1.0/dr6_data_cmbonly.fits ]; then
  echo "   Download dr6_data_cmbonly.tar.gz (ACT DR6, "CMB-only likelihood") from"
  echo "   https://lambda.gsfc.nasa.gov/product/act/actadv_prod_table.html"
  echo "   then: mkdir -p /tmp/actdata && tar -xzf dr6_data_cmbonly.tar.gz -C /tmp/actdata"
  echo "   (expected sha256 of the .fits: see README)"
fi
echo "== 8. Optional: full Planck likelihoods for the CamSpec check (cobaya, GitHub release CobayaSampler/planck_native_data)"
if python3 -c "import cobaya" 2>/dev/null; then
  cobaya-install planck_NPIPE_highl_CamSpec.TTTEEE planck_2018_lowl.TT -p "${COBAYA_PACKAGES:-/tmp/cpk}"
else
  echo "   cobaya not installed: skipped (pip install cobaya)"
fi
echo "Done."
