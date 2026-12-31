"""Render the guide's teaching figures. Requires numpy and matplotlib.
Run from any directory: python3 make_figures.py
"""
from pathlib import Path
import json, math, os, tempfile

ROOT = Path(__file__).resolve().parent
os.environ.setdefault('MPLCONFIGDIR', str(Path(tempfile.gettempdir())/'gln-for-dummies-matplotlib'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

data = json.loads((ROOT/'experiments.json').read_text())
FIG = ROOT/'figures'
FIG.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,
                     'axes.spines.top':False,'axes.spines.right':False,
                     'figure.facecolor':'#ffffff','axes.facecolor':'#ffffff',
                     'axes.labelcolor':'#202b36','text.color':'#202b36',
                     'xtick.color':'#4b5966','ytick.color':'#4b5966',
                     'savefig.dpi':180})
blue,purple,orange = '#2168a8','#7853a3','#c36c21'

def save(fig,name):
    fig.savefig(FIG/(name+'.png'),bbox_inches='tight')
    fig.savefig(FIG/(name+'.svg'),bbox_inches='tight')
    plt.close(fig)

f = next(x for x in data['elliptic'] if x['p']==5)
fig,axes=plt.subplots(1,2,figsize=(10,4.5),layout='constrained')
for ax,normalized in zip(axes,[False,True]):
    scale=math.sqrt(5) if normalized else 1
    r=math.sqrt(5)/scale
    z=complex(*f['alpha'])/scale
    angle=np.linspace(0,2*np.pi,400)
    ax.plot(r*np.cos(angle),r*np.sin(angle),color=blue,lw=1.6)
    ax.axhline(0,color='#b7c3cd',lw=.7);ax.axvline(0,color='#b7c3cd',lw=.7)
    ax.scatter([z.real,z.real],[z.imag,-z.imag],s=65,color=purple,zorder=3)
    for zz,label in [(z,'α'),(z.conjugate(),'β')]:
        ax.annotate(label,(zz.real,zz.imag),xytext=(9,4),textcoords='offset points',color=purple)
    ax.set_aspect('equal'); ax.set_xlim(-r*1.3,r*1.3);ax.set_ylim(-r*1.3,r*1.3)
    ax.set_xlabel('Real part');ax.set_ylabel('Imaginary part')
    ax.set_title('Normalized by √5: radius 1' if normalized else 'Arithmetic eigenvalues: radius √5')
fig.suptitle('One Frobenius polynomial, two normalizations\nE: y² = x³ − x + 1; p = 5; #E(F₅) = 8; a₅ = −2',fontsize=13)
save(fig,'frobenius-normalization')

rows=data['elliptic']; ps=np.array([x['p'] for x in rows]); ts=np.array([x['normalized_trace'] for x in rows])
fig,axes=plt.subplots(1,2,figsize=(11,4),gridspec_kw={'width_ratios':[1.7,1]},layout='constrained')
axes[0].scatter(ps,ts,s=11,color=blue,alpha=.75)
for y in [-2,2]:axes[0].axhline(y,color=orange,lw=1,linestyle='--')
axes[0].set(xlabel='Good prime p',ylabel='aₚ / √p',ylim=(-2.2,2.2),title='Observed normalized traces')
axes[1].hist(ts,bins=np.linspace(-2,2,15),density=True,color=blue,alpha=.65,label='Finite sample')
x=np.linspace(-2,2,401);axes[1].plot(x,np.sqrt(np.maximum(0,4-x*x))/(2*np.pi),color=orange,lw=2,label='SU(2) reference')
axes[1].set(xlabel='aₚ / √p',ylabel='Density',title='Distribution comparison')
axes[1].legend(frameon=False,fontsize=9)
fig.suptitle('E: y² = x³ − x + 1, good primes below 2,000\nFinite illustration; a histogram does not establish equidistribution',fontsize=12)
save(fig,'prime-traces')

fig,axes=plt.subplots(1,2,figsize=(10.5,4),layout='constrained')
w=np.array(data['filtration']['weights']); thresholds=np.linspace(-3,4,500)
tails=np.array([np.mean(w>=t) for t in thresholds])
axes[0].step(thresholds,tails,where='post',color=blue,lw=2)
axes[0].set(xlabel='Threshold t',ylabel='Normalized rank',ylim=(-.05,1.05),title='Finite flag: rank is a distribution tail')
axes[0].text(.04,.1,'Weights: −2, −1, 0, 0, 1, 3',transform=axes[0].transAxes,fontsize=10)
rng=np.random.default_rng(1729);z=rng.standard_normal((2,1800));X=z[0]+2*z[1];Y=2*z[0]-z[1]
axes[1].scatter(X,Y,s=6,alpha=.25,color=purple)
axes[1].set(xlabel='X = Z₁ + 2Z₂',ylabel='Y = 2Z₁ − Z₂',title='Gaussian readings with covariance zero')
axes[1].set_aspect('equal',adjustable='datalim')
fig.suptitle('Finite teaching models for the ranked/Gaussian substrate',fontsize=13)
save(fig,'rank-and-gaussian')

fig,ax=plt.subplots(figsize=(8,4),layout='constrained')
t=np.linspace(0,5,300)
for sigma,color in [(.3,blue),(.5,purple),(.7,orange)]:
    ax.plot(t,np.exp((sigma-.5)*t),color=color,lw=2,label=f'Re(ρ) = {sigma}')
ax.set(xlabel='Flow time t',ylabel='Norm after removing e^(t/2)',title='Why a unitary normalized flow singles out Re(ρ) = ½')
ax.legend(frameon=False);ax.axhline(1,color='#b7c3cd',lw=.6)
save(fig,'spectral-scaling')

fig,ax=plt.subplots(figsize=(11,6),layout='constrained');ax.set_axis_off()
boxes={
    'geometry':(.04,.66,.36,.23,'Geometry','Equations, curves, covers, cohomology'),
    'galois':(.60,.66,.36,.23,'Arithmetic symmetry','Galois actions → matrices'),
    'spectra':(.04,.10,.36,.23,'Automorphic spectra','Hecke operators → eigenforms'),
    'polys':(.60,.10,.36,.23,'Prime fingerprints','Characteristic polynomials → L-factors')}
from matplotlib.patches import FancyBboxPatch
for key,(x,y,wid,hei,title,sub) in boxes.items():
    patch=FancyBboxPatch((x,y),wid,hei,boxstyle='round,pad=0.015',transform=ax.transAxes,
                        facecolor='#f0f5fa',edgecolor=blue,linewidth=1.2)
    ax.add_patch(patch);ax.text(x+wid/2,y+hei*.66,title,ha='center',va='center',fontsize=14,weight='medium',transform=ax.transAxes)
    ax.text(x+wid/2,y+hei*.30,sub,ha='center',va='center',fontsize=10,transform=ax.transAxes)
def arrow(a,b,text,xy):
    ax.annotate('',xy=b,xytext=a,xycoords='axes fraction',arrowprops={'arrowstyle':'<->','color':purple,'lw':1.7})
    ax.text(*xy,text,ha='center',va='center',fontsize=10,color=purple,transform=ax.transAxes,
            bbox={'facecolor':'white','edgecolor':'none','pad':4})
arrow((.42,.77),(.58,.77),'Realization / reconstruction',(.50,.95))
arrow((.78,.64),(.78,.35),'Frobenius',(.87,.50))
arrow((.42,.21),(.58,.21),'Satake / Hecke',(.50,.05))
arrow((.22,.64),(.22,.35),'Covers / codes / theta',(.22,.50))
fig.suptitle('A conceptual map of gln\nArrows summarize families of theorems with hypotheses; this is not the import graph',fontsize=14)
save(fig,'concept-map')
print('Rendered', len(list(FIG.glob('*.png'))),'figures to',FIG)
