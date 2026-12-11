"""Conceptual freshwater cross-section, 55 x 50 mm.

Water-level history changes the physical and chemical setting of gas reactions,
storage and exchange. Symbols and arrows identify pathways, not measured rates
or a universal sign of the greenhouse-gas response. Editable vector outputs
contain no simulated or observed numerical data.
"""
from pathlib import Path
import numpy as np
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, Circle, FancyArrowPatch
from matplotlib.colors import LinearSegmentedColormap

mpl.rcParams.update({'font.family': 'sans-serif',
                     'font.sans-serif': ['DejaVu Sans'],
                     'font.size': 10, 'svg.fonttype': 'none',
                     'mathtext.fontset': 'dejavusans',
                     'pdf.fonttype': 42, 'svg.hashsalt': 'ds-ghg-toc-v2'})
OUT = Path(__file__).resolve().parent
fig = plt.figure(figsize=(55/25.4, 50/25.4), facecolor='white')
ax = fig.add_axes([0, 0, 1, 1])
ax.set(xlim=(0,55), ylim=(0,50), aspect='equal'); ax.axis('off')
ink='#273e48'; teal='#267f89'; rust='#b76343'; gold='#d7aa53'
water='#dcecf0'; blue='#74a7b8'; earth='#c9bb9e'; darkearth='#9b8f76'

def arrow(a,b,color=ink,lw=.85,rad=0,style='-|>',scale=7,**kwargs):
    p=FancyArrowPatch(a,b,arrowstyle=style,connectionstyle=f'arc3,rad={rad}',
                      mutation_scale=scale,lw=lw,color=color,**kwargs)
    ax.add_patch(p); return p

def label(x,y,s,color=ink,ha='center',va='center',**kw):
    return ax.text(x,y,s,fontsize=10,color=color,ha=ha,va=va,**kw)

# Continuous submerged bed: the dashed level also remains above the entire bed.
bedx=np.linspace(3,50,250)
bedy=12+10*np.exp(-((bedx-3)/11)**2)
waterpoly=np.column_stack([np.r_[3,50,bedx[::-1]],
                           np.r_[35.5,35.5,bedy[::-1]]])
clip=Polygon(waterpoly,closed=True,facecolor='none',edgecolor='none')
ax.add_patch(clip)
cmap=LinearSegmentedColormap.from_list('depth',['#b7d3dd','#e9f4f4'])
for k in range(80):
    band=Rectangle((3,11+24.5*k/80),47,24.5/80+.01,
                   facecolor=cmap(k/79),edgecolor='none',zorder=0)
    band.set_clip_path(clip); ax.add_patch(band)
sed=Polygon(np.column_stack([np.r_[bedx,50,3],np.r_[bedy,7,7]]),
            facecolor='#d6cbb4',edgecolor='none',zorder=1)
ax.add_patch(sed)
# Fine depositional texture; deterministic, original vector marks.
rng=np.random.default_rng(8)
for _ in range(110):
    x=rng.uniform(3.4,49.7); y=rng.uniform(7.4,20.5)
    if y < 11.7+10*np.exp(-((x-3)/11)**2):
        ax.plot([x,x+.22],[y,y+.04],lw=.32,color=darkearth,alpha=.35,zorder=2)
ax.plot(bedx,bedy,color='#8c876f',lw=.85,zorder=5)
# Reactive interface ribbon; no quantitative oxygen-penetration depth is implied.
ax.fill_between(bedx,bedy,bedy+.55,color='#a6c8bd',alpha=.8,zorder=3)
ax.plot([3,50],[35.5,35.5],color=blue,lw=.9,zorder=6)
ax.plot([3,50],[30.5,30.5],color=blue,lw=.65,ls=(0,(3,2)),alpha=.8,zorder=6)
arrow((48.3,30.6),(48.3,35.4),color=blue,lw=.65,style='<->',scale=5,zorder=8)
arrow((51.4,12),(51.4,35.5),color=blue,lw=.65,style='<->',scale=6)
label(53.0,24,'Depth',rotation=90,color=teal)

# Global-change forcing is conveyed by a sun and delivery of nutrients.
sun=(9,41.5)
ax.add_patch(Circle(sun,1.65,facecolor='#efce7b',edgecolor=gold,lw=.6))
for angle in np.linspace(0,2*np.pi,10,endpoint=False):
    a=np.array(sun)+2.25*np.array([np.cos(angle),np.sin(angle)])
    b=np.array(sun)+2.95*np.array([np.cos(angle),np.sin(angle)])
    ax.plot([a[0],b[0]],[a[1],b[1]],color=gold,lw=.65,solid_capstyle='round')
for x0,x1,y1,alpha in [(9,13,21,.7),(11,24,14,.45),(13,37,16,.23)]:
    arrow((x0,37.7),(x1,y1),color=gold,lw=1.15,scale=7,alpha=alpha,zorder=4)
label(44.5,42,'N, P',color='#7c8b63')
arrow((44.5,39),(44.5,33),color='#879774',lw=.85,scale=7,zorder=6)
for x,y in [(43,31.6),(45.1,29.5),(42.8,26.9)]:
    ax.add_patch(Circle((x,y),.28,facecolor='#a2ae85',edgecolor='none',zorder=6))

# Oxygen renewal, sediment reactions, and gas retention share the same scene.
arrow((18,32.5),(12,24),color=teal,rad=.38,lw=.9,scale=7,zorder=6)
label(8.4,27.5,r'$\mathrm{O}_{2}$',color=teal)
arrow((17,14.6),(23,15.5),color=rust,rad=-.6,lw=.95,scale=7,zorder=7)
arrow((23,13.1),(17.3,12.5),color=teal,rad=-.55,lw=.95,scale=7,zorder=7)
label(19.8,16.8,'+',color=rust)
label(20.2,10.8,'−',color=teal)
# Dissolved molecules (filled marks) and methane free gas (outlined cavities).
for x,y in [(28,21),(31,18.6),(34.7,23.2),(39.3,20),(37,16.9),(32.4,25)]:
    ax.add_patch(Circle((x,y),.24,facecolor=teal,edgecolor='none',alpha=.75,zorder=6))
label(35.6,27.5,'Storage',color=ink)
for x,y,r in [(39.9,10.1,.9),(42.1,9.5,.65),(43.7,10.7,.8)]:
    ax.add_patch(Circle((x,y),r,facecolor='#f7f2e6',edgecolor=rust,lw=.65,zorder=6))
label(33.8,9.2,r'$\mathrm{CH}_{4}$',color=rust)
for x,y,r in [(41.1,15.3,.52),(42.1,20.6,.52),(42.8,25.8,.52)]:
    ax.add_patch(Circle((x,y),r,facecolor='white',edgecolor=rust,lw=.65,zorder=7))
arrow((42.8,27.5),(39.6,39),color=rust,rad=.1,lw=.8,scale=7,zorder=7)
# Bidirectional exchange avoids imposing a universal net emission direction.
arrow((25,32.7),(25,42.1),color=teal,lw=.8,scale=7,zorder=7)
arrow((29,41.6),(29,33),color=teal,lw=.8,scale=7,zorder=7)
label(27.5,47.1,r'$\mathbf{CO}_{\mathbf{2}}\quad\mathbf{CH}_{\mathbf{4}}\quad\mathbf{N}_{\mathbf{2}}\mathbf{O}$')
label(27.5,3.2,'Magnitude and timing')

# Preserve nominal dimensions; no tight bounding box changes journal geometry.
for ext in ('pdf','svg'):
    fig.savefig(OUT/f'ToC_Graphic.{ext}',metadata={'Date':None} if ext=='svg' else {'CreationDate':None,'ModDate':None})
fig.savefig(OUT/'ToC_Graphic.png',dpi=600)
plt.close(fig)
