#!/usr/bin/env bash
# Prépare l'environnement de reproduction.
# Les scripts utilisent des chemins historiques (/tmp/...) : ce script les crée, pour reproduire les calculs à l'identique.
# Usage : bash setup/setup.sh        (depuis la racine du repo)
set -euo pipefail
REPO=$(cd "$(dirname "$0")/.." && pwd)
P5=$REPO/passes/05_mecanismes_mcmc

echo "== 1. CLASS (build principal : G variable, m_e(I), création de poussière VCREA)"
if [ ! -x /tmp/class_public/class ]; then
  git clone https://github.com/lesgourg/class_public /tmp/class_public
  git -C /tmp/class_public checkout "$(head -1 $REPO/class/UPSTREAM_COMMIT)"
  git -C /tmp/class_public apply "$REPO/class/class_full.patch"
  make -C /tmp/class_public -j4 class
fi

echo "== 2. CLASS (build « MIM », fluide mimétique, utilisé seulement par passes/02_puits_negatif)"
if [ ! -x /tmp/class_mim/class ]; then
  git clone https://github.com/lesgourg/class_public /tmp/class_mim
  git -C /tmp/class_mim checkout "$(head -1 $REPO/class/UPSTREAM_COMMIT)"
  git -C /tmp/class_mim apply "$REPO/class/class_mim.patch" || echo "  (class_mim.patch : appliquer à la main si le contexte diffère)"
  make -C /tmp/class_mim -j4 class || true
fi
echo "   -> pour la passe 02 : export CLASS_EXE=/tmp/class_mim/class"

echo "== 3. Données publiques : DESI DR2 BAO, Pantheon+"
mkdir -p /tmp/dl && cp "$REPO/common/fetch_data.py" /tmp/dl/ && python3 /tmp/dl/fetch_data.py

echo "== 4. Planck plik-lite (planck-lite-py)"
[ -d /tmp/planck-lite-py ] || git clone https://github.com/heatherprince/planck-lite-py /tmp/planck-lite-py

echo "== 5. Modules communs des premières passes (ex-/tmp/ev)"
[ -e /tmp/ev ] || ln -s "$REPO/common" /tmp/ev

echo "== 6. Répertoire de travail et gabarit C_l (P-ACT, prolongement jusqu'à l = 8600)"
mkdir -p /tmp/fit && cp "$P5/templates/fid_cl_8600.npy" /tmp/fit/

echo "== 7. Lensing Planck PR4 et SPT-3G D1 (dépôts publics)"
T=$(mktemp -d)
git clone --depth 1 https://github.com/carronj/planck_PR4_lensing "$T/pr4"
mkdir -p "$P5/data_pr4" && cp -r "$T"/pr4/planckpr4lensing/data_pr4/pp_consext8_npipe_smicaed_TiPi_jTP_pre30T_kfilt_rdn0cov_PS1* "$P5/data_pr4/"
GIT_LFS_SKIP_SMUDGE=1 git clone --depth 1 https://github.com/SouthPoleTelescope/spt_candl_data "$T/spt"
mkdir -p "$P5/data_spt3g" "$P5/data_spt3g_kk"
cp -r "$T"/spt/spt_candl_data/SPT3G_D1_TnE_v0/lite/* "$P5/data_spt3g/"
G="$T"/spt/spt_candl_data/SPT3G_D1_KK_v0/GMV
cp -r "$G"/SPT3G_D1_KK_GMV_bdp.txt "$G"/SPT3G_D1_KK_GMV_cov_noCMBmarg.txt "$G"/emulator "$G"/linear_corrections "$G"/windows "$P5/data_spt3g_kk/"
rm -rf "$T"

echo "== 8. ACT DR6 CMB-only (à télécharger à la main depuis NASA LAMBDA)"
if [ ! -f /tmp/actdata/v1.0/dr6_data_cmbonly.fits ]; then
  echo "   Télécharger dr6_data_cmbonly.tar.gz (ACT DR6, « CMB-only likelihood ») depuis"
  echo "   https://lambda.gsfc.nasa.gov/product/act/actadv_prod_table.html"
  echo "   puis : mkdir -p /tmp/actdata && tar -xzf dr6_data_cmbonly.tar.gz -C /tmp/actdata"
  echo "   (sha256 attendu du .fits : voir README)"
fi
echo "Terminé."
