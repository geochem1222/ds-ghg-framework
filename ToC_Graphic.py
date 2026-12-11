"""Original conceptual ToC artwork; 110 x 20 mm, with no plotted data.

Run beside Figure_3.py. PDF/SVG/PNG outputs are written beside this script.
All annotations are at least 10 pt at the nominal publication dimensions.
"""
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch, Circle

mpl.rcParams.update({'font.family':'sans-serif','font.sans-serif':['Arial','DejaVu Sans'],
                     'svg.fonttype':'none','pdf.fonttype':42,'font.size':10})
out=Path(__file__).resolve().parent
fig=plt.figure(figsize=(110/25.4,20/25.4),facecolor='white')
ax=fig.add_axes([0,0,1,1]);ax.set(xlim=(0,1),ylim=(0,1));ax.axis('off')
ink='#293c45';water='#dcebf2';edge='#7c9faf';sediment='#ddd9d0'
forcing='#c19a40';gas='#267e88'
ax.text(.135,.86,'Water depth',ha='center',va='center',fontsize=10,color=ink)
ax.text(.46,.86,'Sources / sinks',ha='center',va='center',fontsize=10,color=ink)
ax.text(.825,.86,'Storage / exchange',ha='center',va='center',fontsize=10,color=ink)
for x,h in [(.035,.41),(.145,.65)]:
    ax.add_patch(Rectangle((x,.16),.075,h-.16,facecolor=water,edgecolor='none'))
    ax.plot([x,x+.075],[h,h],color=edge,lw=1.0)
    ax.add_patch(Rectangle((x,.07),.075,.09,facecolor=sediment,edgecolor='none'))
    ax.plot([x,x+.075],[.16,.16],color='#8a8274',lw=.7)
def arrow(a,b,color=ink):
    ax.add_patch(FancyArrowPatch(a,b,arrowstyle='-|>',mutation_scale=8,color=color,lw=.8))
arrow((.245,.38),(.32,.38))
for x,symbol,color in [(.385,'+',forcing),(.53,'−',gas)]:
    # Source and sink signs denote gross processes, not numerical rates.
    ax.add_patch(Rectangle((x-.027,.18),.054,.40,facecolor='white',edgecolor=color,lw=.9))
    ax.text(x,.38,symbol,ha='center',va='center',fontsize=10,color=color)
arrow((.419,.38),(.495,.38),edge)
arrow((.577,.38),(.65,.38))
ax.add_patch(Rectangle((.685,.12),.12,.51,facecolor=water,edgecolor=edge,lw=.8))
ax.text(.745,.375,'Gas',ha='center',va='center',fontsize=10,color=ink)
ax.add_patch(FancyArrowPatch((.82,.38),(.91,.38),arrowstyle='<->',mutation_scale=8,color=gas,lw=.8))
ax.text(.96,.38,'Air',ha='center',va='center',fontsize=10,color=ink)
for ext in ['pdf','svg']:
    fig.savefig(out/('ToC_Graphic.'+ext))
fig.savefig(out/'ToC_Graphic.png',dpi=600)
plt.close(fig)
