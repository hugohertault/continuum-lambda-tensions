"""Figures du README, produites à partir des résultats stockés dans le repo (aucun recalcul CLASS).
Usage : python3 figures/make_figures.py   (depuis la racine du repo)"""
import os, json, numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE=os.path.dirname(os.path.abspath(__file__)); P5=os.path.join(HERE,'..','passes','05_mecanismes_mcmc')
CH=os.path.join(P5,'chains'); SUF='_pact_lens_spt_sptlens_nl'
BLUE,ORANGE,AQUA='#257de0','#f47230','#00b894'; INK='#191919'; INK2='#666666'; GRID='#e6e6e6'; BAND='#d9d9d9'
COL={'LCDM':BLUE,'meBBN':ORANGE,'full':AQUA}
LAB={'LCDM':'ΛCDM','meBBN':'m_e(I) + BBN','full':'w0wa + m_e(I) + BBN'}
SH0ES=(73.04,1.04)
plt.rcParams.update({'font.size':11,'axes.edgecolor':INK2,'axes.labelcolor':INK,'xtick.color':INK2,'ytick.color':INK2,
                     'axes.spines.top':False,'axes.spines.right':False,'axes.grid':True,'grid.color':GRID,'grid.linewidth':0.8,
                     'axes.axisbelow':True,'figure.dpi':150,'savefig.bbox':'tight','legend.frameon':False})
T=json.load(open(os.path.join(CH,"tensions_pact_lens_spt_sptlens_nl.json")))
def save(fig,name): fig.savefig(os.path.join(HERE,name)); plt.close(fig); print('écrit',name)

# 1. H0 par modèle (MCMC finales), avec et sans SH0ES
fig,ax=plt.subplots(figsize=(7.2,3.2))
ax.axvspan(SH0ES[0]-SH0ES[1],SH0ES[0]+SH0ES[1],color=BAND,lw=0); ax.text(SH0ES[0],2.62,'SH0ES 73.04 ± 1.04',ha='center',va='bottom',color=INK2,fontsize=9)
for i,m in enumerate(['LCDM','meBBN','full']):
    y=2-i; h,s=T[m]['H0']; hs,ss=T[m]['H0_SH0ES']
    ax.errorbar(h,y+0.12,xerr=s,fmt='o',ms=8,color=COL[m],ecolor=COL[m],elinewidth=2,capsize=0,mec='white',mew=2)
    ax.errorbar(hs,y-0.12,xerr=ss,fmt='D',ms=7,color='white',ecolor=COL[m],elinewidth=2,capsize=0,mec=COL[m],mew=2)
    ax.text(h,y+0.3,f'{h:.2f} ± {s:.2f}',ha='center',va='bottom',fontsize=9,color=INK)
    ax.text(hs+ss+0.12,y-0.12,f'avec SH0ES {hs:.2f}  ·  tension {T[m]["Q_DMAP"]:.1f}σ',va='center',fontsize=9,color=INK2)
ax.set_yticks([2,1,0]); ax.set_yticklabels([LAB[m] for m in ['LCDM','meBBN','full']]); ax.set_ylim(-0.6,2.9)
ax.set_xlim(66.6,74.6); ax.set_xlabel('H₀ (km/s/Mpc)'); ax.grid(axis='y',visible=False)
ax.plot([],[],'o',color=INK2,label='sans SH0ES'); ax.plot([],[],'D',mfc='white',mec=INK2,label='avec SH0ES'); ax.legend(loc='upper left',bbox_to_anchor=(0,-0.2),ncol=2,fontsize=9)
ax.set_title('H₀ par modèle — P-ACT + SPT-3G + lensing + DESI DR2 + Pantheon+',fontsize=11,color=INK,loc='left')
save(fig,'fig1_H0_modeles.png')

# 2. Postérieurs : H0 (petits multiples) et plan H0–δ_*
def load(m,sh='noSH0ES'): return np.load(os.path.join(CH,f'chain_{m}{SUF}_{sh}.npz'))
fig,axs=plt.subplots(1,2,figsize=(10,3.6),gridspec_kw=dict(width_ratios=[1.15,1]))
ax=axs[0]; bins=np.linspace(66,71.5,80)
for m in ['LCDM','meBBN','full']:
    H=load(m)['H0']; c,e=np.histogram(H,bins=bins,density=True); x=0.5*(e[1:]+e[:-1])
    ax.plot(x,c,color=COL[m],lw=2); ax.fill_between(x,c,color=COL[m],alpha=0.12,lw=0)
    ax.plot([],[],color=COL[m],lw=2,label=LAB[m])
ax.axvspan(SH0ES[0]-SH0ES[1],SH0ES[0]+SH0ES[1],color=BAND,lw=0); ax.set_xlim(66,74.5); ax.set_ylim(0,1.95); ax.legend(loc='upper left',bbox_to_anchor=(0.52,0.82),fontsize=9)
ax.text(SH0ES[0],ax.get_ylim()[1]*0.9,'SH0ES',ha='center',color=INK2,fontsize=9)
ax.set_xlabel('H₀ (km/s/Mpc)'); ax.set_ylabel('densité de probabilité'); ax.set_title('Postérieurs de H₀ (sans SH0ES)',loc='left',fontsize=11)
ax=axs[1]; d=load('meBBN'); ch=d['chain']; H=d['H0']; me=100*(ch[:,6]-1)
Hh,xe,ye=np.histogram2d(H,me,bins=60); Hs=np.sort(Hh.ravel())[::-1]; cs=np.cumsum(Hs)/Hs.sum()
lev=[Hs[np.searchsorted(cs,0.954)],Hs[np.searchsorted(cs,0.683)]]
ax.contourf(0.5*(xe[1:]+xe[:-1]),0.5*(ye[1:]+ye[:-1]),Hh.T,levels=[lev[0],lev[1],Hh.max()+1],colors=['#fbd3bf','#f8a37a'])
ax.contour(0.5*(xe[1:]+xe[:-1]),0.5*(ye[1:]+ye[:-1]),Hh.T,levels=lev,colors=[ORANGE],linewidths=1.5)
ax.axhline(0,color=INK2,lw=1,ls='--'); ax.text(66.85,0.05,'ΛCDM (δ_* = 0)',fontsize=9,color=INK2,va='bottom')
ax.set_xlabel('H₀ (km/s/Mpc)'); ax.set_ylabel('δ_* = Δm_e/m_e à la recombinaison (%)'); ax.set_xlim(66.7,71.2)
ax.set_title('m_e(I) + BBN : H₀ suit δ_* (68 % et 95 %)',loc='left',fontsize=11)
save(fig,'fig2_posterieurs.png')

# 3. w0–wa (modèle complet)
d=load('full'); ch=d['chain']; names=list(d['names']); w0=ch[:,names.index('w0')]; wa=ch[:,names.index('wa')]
fig,ax=plt.subplots(figsize=(5,4))
Hh,xe,ye=np.histogram2d(w0,wa,bins=60); Hs=np.sort(Hh.ravel())[::-1]; cs=np.cumsum(Hs)/Hs.sum()
lev=[Hs[np.searchsorted(cs,0.954)],Hs[np.searchsorted(cs,0.683)]]
xc,yc=0.5*(xe[1:]+xe[:-1]),0.5*(ye[1:]+ye[:-1])
ax.contourf(xc,yc,Hh.T,levels=[lev[0],lev[1],Hh.max()+1],colors=['#bfeee4','#66d4bd']); ax.contour(xc,yc,Hh.T,levels=lev,colors=[AQUA],linewidths=1.5)
ax.plot(-1,0,'o',color=INK,ms=7,mec='white',mew=2); ax.text(-1.0,0.08,'ΛCDM',fontsize=9,color=INK,ha='center',va='bottom')
ax.set_xlabel('w₀'); ax.set_ylabel('w_a'); ax.set_title('w0wa + m_e(I) + BBN : énergie noire dynamique',loc='left',fontsize=11)
save(fig,'fig3_w0wa.png')

# 4. Carte des mécanismes : meilleur ajustement de H0, sans → avec SH0ES (Planck-lite + DESI + Pantheon+ ; CLASS complet)
MECA=[('ΛCDM',68.30,68.70,'référence'),('Potentiel tardif libre (4 nœuds)*',67.83,69.17,'plafond tardif'),
      ('Bosse mimétique précoce*',68.01,68.39,'rend l\'énergie à la DM'),('Puits V < 0 (AdS-EDE)',68.46,68.9,'S₈ explose'),
      ('G variable (F(φ)R)',68.52,69.18,'rejeté par CLASS'),('w0wa',67.66,68.99,'H₀ plus bas'),
      ('m_e(I) + BBN',69.14,69.82,'meilleure piste'),('w0wa + m_e(I) + BBN',68.04,69.59,'DDE absorbe m_e')]
fig,ax=plt.subplots(figsize=(8,4.2))
ax.axvspan(SH0ES[0]-SH0ES[1],SH0ES[0]+SH0ES[1],color=BAND,lw=0)
for i,(n,a,b,c) in enumerate(MECA[::-1]):
    col=ORANGE if n=='m_e(I) + BBN' else BLUE
    ax.plot([a,b],[i,i],color=col,lw=2,alpha=0.6); ax.plot(a,i,'o',color=col,ms=8,mec='white',mew=2); ax.plot(b,i,'D',mfc='white',mec=col,ms=7,mew=2)
    ax.text(b+0.15,i,c,va='center',fontsize=9,color=INK2)
ax.set_yticks(range(len(MECA))); ax.set_yticklabels([m[0] for m in MECA[::-1]]); ax.grid(axis='y',visible=False)
ax.set_xlim(67.3,74.4); ax.set_xlabel('H₀ au meilleur ajustement (km/s/Mpc)'); ax.text(SH0ES[0],len(MECA)-0.4,'SH0ES',ha='center',color=INK2,fontsize=9)
ax.plot([],[],'o',color=INK2,label='sans SH0ES'); ax.plot([],[],'D',mfc='white',mec=INK2,label='avec SH0ES'); ax.legend(loc='lower right',fontsize=9)
ax.set_title('Ce que chaque mécanisme peut faire pour H₀',loc='left',fontsize=11)
fig.text(0.01,-0.07,"* priors CMB compressés (passe 01) ; autres : Planck-lite + DESI DR2 + Pantheon+, CLASS complet.",fontsize=8,color=INK2)
save(fig,'fig4_mecanismes.png')

# 5. Deuxième loi : création de poussière maximale permise par V après la recombinaison
Q=json.load(open(os.path.join(P5,'q_transfer2.json'))); zt=[3,10,30,100,300,1000]
fig,ax=plt.subplots(figsize=(6.4,3.8))
for s,col in [(0.25,BLUE),(0.5,ORANGE),(1.0,AQUA)]:
    y=[100*Q[f'{z}_{s}']['D_max'] for z in zt]; ax.plot(zt,y,'-o',color=col,lw=2,ms=8,mec='white',mew=2)
    ax.text(zt[-1]*1.15,y[-1],f's = {s}',va='center',fontsize=9,color=INK)
ax.axhspan(6,13,color=BAND,lw=0); ax.text(40,13.5,'requis pour H₀ = 71–73 (6–13 %)',fontsize=9,color=INK2,va='bottom',ha='center')
ax.set_xscale('log'); ax.set_yscale('log'); ax.set_xlabel('redshift de la transition z_t'); ax.set_ylabel('Δω_c / ω_c maximal (%)')
ax.set_xlim(2.5,2500); ax.set_title('Deuxième loi : poussière que V peut céder (q non croissant)',loc='left',fontsize=11)
save(fig,'fig5_deuxieme_loi.png')
