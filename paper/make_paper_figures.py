"""Figures of the paper (English labels, PDF), from the results stored in the repository (no CLASS run).
Usage: python3 paper/make_paper_figures.py   (from the repository root)"""
import os, json, numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE=os.path.dirname(os.path.abspath(__file__)); P5=os.path.join(HERE,'..','passes','05_mechanisms_mcmc')
CH=os.path.join(P5,'chains'); SUF='_pact_lens_spt_sptlens_nl'
BLUE,ORANGE,AQUA='#257de0','#f47230','#00b894'; INK='#191919'; INK2='#666666'; GRID='#e6e6e6'; BAND='#d9d9d9'
COL={'LCDM':BLUE,'meBBN':ORANGE,'full':AQUA}
LAB={'LCDM':r'$\Lambda$CDM','meBBN':r'$m_e(I)$ + BBN','full':r'$w_0w_a$ + $m_e(I)$ + BBN'}
SH0ES=(73.04,1.04)
plt.rcParams.update({'font.size':10,'axes.edgecolor':INK2,'axes.labelcolor':INK,'xtick.color':INK2,'ytick.color':INK2,
                     'axes.spines.top':False,'axes.spines.right':False,'axes.grid':True,'grid.color':GRID,'grid.linewidth':0.8,
                     'axes.axisbelow':True,'savefig.bbox':'tight','legend.frameon':False,'mathtext.fontset':'cm'})
T=json.load(open(os.path.join(CH,'tensions'+SUF+'.json')))
def save(fig,name):
    fig.savefig(os.path.join(HERE,name))
    if os.environ.get('PREVIEW'): fig.savefig(os.path.join(os.environ['PREVIEW'],name.replace('.pdf','.png')),dpi=100)
    plt.close(fig); print('written',name)
def load(m,sh='noSH0ES'): return np.load(os.path.join(CH,f'chain_{m}{SUF}_{sh}.npz'))

# ---- background used for I(z) and the m_e profile (Planck-like LCDM, massless neutrinos)
h=0.68; om_g=2.47e-5; omr=om_g*(1+0.2271*3.046); omm=0.142; omL=h**2-omr-omm
z=np.logspace(-2,10,4000); a=1/(1+z)
rr,rm,rL=omr*a**-4,omm*a**-3,omL*np.ones_like(a); rho=rr+rm+rL
w=(rr/3-rL)/rho; I=(1-3*w)/10; X=np.maximum(0,3*w)
zstar=1090; Xs=np.interp(zstar,z,X); zoff=z[np.argmin(abs(w))]
print('X_* =',Xs,' z_off =',zoff,' BBN ratio n=1/2:',Xs**-0.5)

# 1. saturation and electron-mass profile
fig,axs=plt.subplots(1,2,figsize=(9.6,3.4))
ax=axs[0]; ax.plot(z,I,color=BLUE,lw=2)
for v,t in [(0.1,r'matter, $I_m=1/10$'),(0.4,r'de Sitter, $2/5$')]:
    ax.axhline(v,color=INK2,lw=0.8,ls='--'); ax.text(2e6,v+0.008,t,fontsize=8.5,color=INK2)
ax.set_xscale('log'); ax.set_xlim(1e-2,1e10); ax.set_ylim(0,0.42); ax.invert_xaxis()
ax.set_xlabel('redshift $z$'); ax.set_ylabel(r'$I=(1-3w_{\rm tot})/10=(1-q)/5$')
ax.set_title('(a) Entanglement saturation of the Hubble diamond',loc='left',fontsize=10)
ax=axs[1]
for n,col in [(0.5,ORANGE),(1.0,INK2)]:
    ax.plot(z,(X/Xs)**n,color=col,lw=2,label=fr'$n={n:g}$'+('  (BBN: $\\times%.2f$)'%(Xs**-n)))
for zz,t in [(1e9,'BBN'),(zstar,'recombination'),(zoff,r'$z=%.1f$: $w_{\rm tot}=0$'%zoff),(0.89,'quasars')]:
    ax.axvline(zz,color=GRID,lw=1.2,zorder=0); ax.text(zz*1.25,3.9,t,rotation=90,fontsize=8,color=INK2,va='top',ha='right')
ax.set_xscale('log'); ax.set_xlim(1e-2,1e10); ax.set_ylim(0,4.4); ax.invert_xaxis()
ax.set_xlabel('redshift $z$'); ax.set_ylabel(r'$\delta m_e/\delta_*=[X/X_*]^n$'); ax.legend(loc='center right',bbox_to_anchor=(1.0,0.36),fontsize=8.5)
ax.set_title(r'(b) Electron mass following $I$, $X=\max(0,3w_{\rm tot})$',loc='left',fontsize=10)
save(fig,'fig1_saturation_me.pdf')

# 2. second law: q(z) for early dark energy, and the dust V may release after recombination
lna=np.linspace(np.log(1e-6),0,200001); aa=np.exp(lna)
omb,omc=0.0224,0.120
def H2(extra=0): return omr*aa**-4+(omb+omc)*aa**-3+(h**2-omr-omb-omc)+extra
def ede(f,zc,wn):
    ac=1/(1+zc); base=H2()[np.argmin(abs(aa-ac))]; rc=f*base/(1-f)
    return 2*rc/(1+(aa/ac)**(3*(1+wn)))
def q(H2v): return -1-0.5*np.gradient(np.log(H2v),lna)
fig,axs=plt.subplots(1,2,figsize=(9.6,3.4))
ax=axs[0]; zz=1/aa-1
for lab,H2v,col,ls in [(r'$\Lambda$CDM',H2(),INK,'-'),(r'EDE $n=3$, $f=0.05$',H2(ede(0.05,3500,0.5)),BLUE,'-'),
                       (r'EDE $n=3$, $f=0.10$',H2(ede(0.10,3500,0.5)),ORANGE,'-'),(r'kinetic $w\to1$, $f=0.10$',H2(ede(0.10,3500,1.0)),AQUA,'-')]:
    ax.plot(zz,q(H2v),color=col,lw=1.8,ls=ls,label=lab)
ax.set_xscale('log'); ax.set_xlim(2e5,30); ax.set_ylim(0.45,1.02); ax.set_xlabel('redshift $z$'); ax.set_ylabel('deceleration $q$')
ax.legend(loc='lower left',fontsize=8.5); ax.set_title(r'(a) $\dot I\geq0\Leftrightarrow\dot q\leq0$: EDE makes $q$ rise',loc='left',fontsize=10)
Q=json.load(open(os.path.join(P5,'q_transfer2.json'))); zt=[3,10,30,100,300,1000]
ax=axs[1]
for s,col in [(0.25,BLUE),(0.5,ORANGE),(1.0,AQUA)]:
    y=[100*Q[f'{t}_{s}']['D_max'] for t in zt]; ax.plot(zt,y,'-o',color=col,lw=2,ms=6,mec='white',mew=1.5,label=f'width $s={s}$')
ax.axhspan(6,13,color=BAND,lw=0); ax.text(40,14,r'needed for $H_0=71$–$73$',fontsize=8.5,color=INK2,va='bottom',ha='center')
ax.set_xscale('log'); ax.set_yscale('log'); ax.set_xlabel(r'transition redshift $z_t$'); ax.set_ylabel(r'maximal created dust $D$ (%)')
ax.legend(loc='upper left',fontsize=8.5); ax.set_xlim(2.5,1300)
ax.set_title(r'(b) Dust released by $V$ allowed by the law',loc='left',fontsize=10)
save(fig,'fig2_second_law.pdf')

# 3. mechanisms map
MECA=[(r'$\Lambda$CDM',68.30,68.70,'reference'),('free late potential (4 nodes)*',67.83,69.17,'late-time ceiling'),
      (r'early bump $V>0$*',68.01,68.39,'energy returns to the dust'),(r'negative well $V<0$',68.46,68.89,r'$S_8$ rises'),
      (r'varying $G$, $F(\varphi)R$',68.52,69.18,'rejected by the full CMB'),(r'$w_0w_a$',67.66,68.99,r'lower $H_0$'),
      (r'$m_e(I)$ + BBN',69.14,69.82,'best case'),(r'$w_0w_a$ + $m_e(I)$ + BBN',68.04,69.59,r'DDE absorbs $m_e$')]
fig,ax=plt.subplots(figsize=(7.6,3.9))
ax.axvspan(SH0ES[0]-SH0ES[1],SH0ES[0]+SH0ES[1],color=BAND,lw=0)
for i,(n,a0,b0,c) in enumerate(MECA[::-1]):
    col=ORANGE if n==r'$m_e(I)$ + BBN' else BLUE
    ax.plot([a0,b0],[i,i],color=col,lw=2,alpha=0.6); ax.plot(a0,i,'o',color=col,ms=7,mec='white',mew=1.5); ax.plot(b0,i,'D',mfc='white',mec=col,ms=6,mew=1.5)
    ax.text(b0+0.15,i,c,va='center',fontsize=8.5,color=INK2)
ax.set_yticks(range(len(MECA))); ax.set_yticklabels([m[0] for m in MECA[::-1]]); ax.grid(axis='y',visible=False)
ax.set_xlim(67.3,74.4); ax.set_xlabel(r'best-fit $H_0$ (km/s/Mpc)'); ax.text(SH0ES[0],len(MECA)-0.45,'SH0ES',ha='center',color=INK2,fontsize=8.5)
ax.plot([],[],'o',color=INK2,label='without SH0ES'); ax.plot([],[],'D',mfc='white',mec=INK2,label='with SH0ES'); ax.legend(loc='lower right',fontsize=8.5)
fig.text(0.01,-0.05,"* distance priors; others: Planck plik-lite + DESI DR2 + Pantheon+, full CLASS.",fontsize=8,color=INK2)
save(fig,'fig3_mechanisms.pdf')

# 4. H0 per model (final MCMC)
fig,ax=plt.subplots(figsize=(7.2,3.0))
ax.axvspan(SH0ES[0]-SH0ES[1],SH0ES[0]+SH0ES[1],color=BAND,lw=0); ax.text(SH0ES[0],2.62,r'SH0ES $73.04\pm1.04$',ha='center',va='bottom',color=INK2,fontsize=8.5)
for i,m in enumerate(['LCDM','meBBN','full']):
    y=2-i; hh,s=T[m]['H0']; hs,ss=T[m]['H0_SH0ES']
    ax.errorbar(hh,y+0.12,xerr=s,fmt='o',ms=7,color=COL[m],ecolor=COL[m],elinewidth=2,capsize=0,mec='white',mew=1.5)
    ax.errorbar(hs,y-0.12,xerr=ss,fmt='D',ms=6,color='white',ecolor=COL[m],elinewidth=2,capsize=0,mec=COL[m],mew=1.5)
    ax.text(hh,y+0.3,fr'${hh:.2f}\pm{s:.2f}$',ha='center',va='bottom',fontsize=8.5,color=INK)
    ax.text(hs+ss+0.12,y-0.12,fr'with SH0ES ${hs:.2f}$, tension ${T[m]["Q_DMAP"]:.1f}\sigma$',va='center',fontsize=8.5,color=INK2)
ax.set_yticks([2,1,0]); ax.set_yticklabels([LAB[m] for m in ['LCDM','meBBN','full']]); ax.set_ylim(-0.6,2.9)
ax.set_xlim(66.6,74.6); ax.set_xlabel(r'$H_0$ (km/s/Mpc)'); ax.grid(axis='y',visible=False)
ax.plot([],[],'o',color=INK2,label='without SH0ES'); ax.plot([],[],'D',mfc='white',mec=INK2,label='with SH0ES'); ax.legend(loc='upper left',bbox_to_anchor=(0,-0.22),ncol=2,fontsize=8.5)
save(fig,'fig4_H0_models.pdf')

# 5. posteriors: H0 and the H0-delta_* plane; w0-wa
def contours(ax,x,y,cf,cl):
    Hh,xe,ye=np.histogram2d(x,y,bins=60); Hs=np.sort(Hh.ravel())[::-1]; cs=np.cumsum(Hs)/Hs.sum()
    lev=[Hs[np.searchsorted(cs,0.954)],Hs[np.searchsorted(cs,0.683)]]; xc,yc=0.5*(xe[1:]+xe[:-1]),0.5*(ye[1:]+ye[:-1])
    ax.contourf(xc,yc,Hh.T,levels=[lev[0],lev[1],Hh.max()+1],colors=cf); ax.contour(xc,yc,Hh.T,levels=lev,colors=[cl],linewidths=1.3)
fig,axs=plt.subplots(1,3,figsize=(12,3.4),gridspec_kw=dict(width_ratios=[1.15,1,1]))
ax=axs[0]; bins=np.linspace(66,71.5,80)
for m in ['LCDM','meBBN','full']:
    H=load(m)['H0']; c,e=np.histogram(H,bins=bins,density=True); x=0.5*(e[1:]+e[:-1])
    ax.plot(x,c,color=COL[m],lw=1.8,label=LAB[m]); ax.fill_between(x,c,color=COL[m],alpha=0.12,lw=0)
ax.axvspan(SH0ES[0]-SH0ES[1],SH0ES[0]+SH0ES[1],color=BAND,lw=0); ax.set_xlim(66,74.5); ax.set_ylim(0,1.95)
ax.legend(loc='upper left',bbox_to_anchor=(0.45,0.85),fontsize=8); ax.text(SH0ES[0],1.75,'SH0ES',ha='center',color=INK2,fontsize=8.5)
ax.set_xlabel(r'$H_0$ (km/s/Mpc)'); ax.set_ylabel('posterior density'); ax.set_title(r'(a) $H_0$ without SH0ES',loc='left',fontsize=10)
ax=axs[1]; d=load('meBBN'); contours(ax,d['H0'],100*(d['chain'][:,6]-1),['#fbd3bf','#f8a37a'],ORANGE)
ax.axhline(0,color=INK2,lw=1,ls='--'); ax.set_xlabel(r'$H_0$ (km/s/Mpc)'); ax.set_ylabel(r'$\delta_*$ (%)'); ax.set_xlim(66.7,71.2); ax.set_ylim(-0.7,1.8)
ax.set_title(r'(b) $m_e(I)$ + BBN',loc='left',fontsize=10)
ax=axs[2]; d=load('full'); ch=d['chain']; nm=list(d['names'])
contours(ax,ch[:,nm.index('w0')],ch[:,nm.index('wa')],['#bfeee4','#66d4bd'],AQUA)
ax.plot(-1,0,'o',color=INK,ms=6,mec='white',mew=1.5); ax.text(-1.0,0.08,r'$\Lambda$CDM',fontsize=8.5,ha='center',va='bottom')
ax.set_xlabel(r'$w_0$'); ax.set_ylabel(r'$w_a$'); ax.set_title(r'(c) $w_0w_a$ + $m_e(I)$ + BBN',loc='left',fontsize=10)
fig.tight_layout(); save(fig,'fig5_posteriors.pdf')
