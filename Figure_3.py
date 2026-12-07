"""Illustrative paired flux responses and their integrals. Run with numpy and matplotlib."""
from pathlib import Path
import argparse
import numpy as np
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--preview", type=Path, help="Optional PNG preview path")
args = parser.parse_args()
out = Path(__file__).resolve().parent
t=np.linspace(0,1,1001)
pulse_start,pulse_end=.12,.47
drop_start,drop_end=.60,.78
def pulse(left,right):
    # Smooth finite-duration pulse with unit time integral.
    u=np.clip((t-left)/(right-left),0,1)
    return 2*np.sin(np.pi*u)**2/(right-left)*((t>left)&(t<right))
# Dimensionless event budgets. Rates below are perturbation minus matched control.
# A positive concentration or inventory anomaly increases outward flux; a negative one allows uptake.
dt=t[1]-t[0]
input_rate=pulse(pulse_start,pulse_end)
u=np.clip((t-drop_start)/(drop_end-drop_start),0,1)
# Rate of fall of the normalized upper water level (unit-integral pulse).
fall_rate=6*u*(1-u)/(drop_end-drop_start)
# Lowering removes well-mixed water. Withdrawal exports dissolved anomalies and heat.
smoother=3*u*u-2*u*u*u
high_depth=1.7-(1.7-.65)*smoother
withdrawal=(1.7-.65)*fall_rate/high_depth
def reservoir(source, release, sink=0.0):
    """Conservative first-order compartment, using step-average flux and stock at the next edge."""
    release=np.broadcast_to(release,t.shape);sink=np.broadcast_to(sink,t.shape)
    stock=np.zeros_like(t);outflow=np.zeros_like(t);loss=np.zeros_like(t)
    for k in range(len(t)-1):
        outflow[k]=release[k]*stock[k]
        loss[k]=sink[k]*stock[k]
        stock[k+1]=stock[k]+dt*(source[k]-outflow[k]-loss[k])
    outflow[-1]=release[-1]*stock[-1];loss[-1]=sink[-1]*stock[-1]
    assert np.isclose(dt*np.sum((source-outflow-loss)[:-1]),stock[-1],atol=1e-9)
    return outflow,loss,stock
def integral(rate):
    # Left rectangle is exact for the step-average flux used by the mass update.
    return np.r_[0,np.cumsum(rate[:-1]*dt)]
# CO2: equal additional mineralization (.32), strong shallow fixation (.70),
# weak deep fixation (.13). Carbon available to respiration includes pre-event organic matter.
def carbon(fixation,gas_exchange,export):
    net=(.32-fixation)*input_rate
    return reservoir(net,gas_exchange,export)[0]
co2_low=carbon(.70,16,0)
co2_high=carbon(.13,4+16*u,withdrawal)
# Heat reservoirs: identical surface input; greater thermal capacity gives a later,
# smaller bed-temperature anomaly under the same heat-loss coefficient.
def methane(capacity,free_fraction,baseline_venting,pressure_venting,survival,oxidation,export):
    _,_,heat_stock=reservoir(input_rate,12/capacity,export)
    temperature=heat_stock/capacity
    production=np.expm1(2.0*temperature)
    bubbles,_,free=reservoir(free_fraction*production,baseline_venting+pressure_venting*fall_rate)
    dissolved_source=(1-free_fraction)*production+(1-survival)*bubbles
    diffusive,dissolved_loss,dissolved=reservoir(dissolved_source,12,oxidation+export)
    flux=survival*bubbles+diffusive
    assert np.isclose(integral(production-flux-dissolved_loss)[-1],free[-1]+dissolved[-1])
    return flux,temperature
ch4_low,Tlow=methane(.65,.28,13,0,.92,2,0)
ch4_high,Thigh=methane(high_depth,.72,.8,1.7,.77,3.5,withdrawal)
# Nitrate added per unit area: lower delivery rate gives smaller and later gross formation.
# Residual nitrate, competing assimilation and N2O reduction are included in the N budget.
def nitrogen(delivery,competing_use,vent,red,export):
    to_bed,other,residual=reservoir(input_rate,delivery,competing_use+export)
    gross=.28*to_bed
    air,removed,stock=reservoir(gross,vent,red+export)
    assert np.isclose(integral(input_rate-other-.72*to_bed-air-removed)[-1],residual[-1]+stock[-1])
    return air
n2o_low=nitrogen(13,2,18,3,0)
n2o_high=nitrogen(4,3,6+10*u,9,withdrawal)
pairs=[(co2_low,co2_high),(ch4_low,ch4_high),(n2o_low,n2o_high)]
assert integral(co2_low)[-1]<0<integral(co2_high)[-1]
assert np.argmax(Thigh)>np.argmax(Tlow) and Thigh.max()<Tlow.max()
assert np.argmax(ch4_high)>np.argmax(ch4_low) and integral(ch4_high)[-1]<integral(ch4_low)[-1]
assert 0<integral(n2o_high)[-1]<integral(n2o_low)[-1]


# Each line is the pulse response relative to its control at the same depth history.
# The same positive vertical scale applies to both curves in each gas row.
mpl.rcParams.update({"font.family":"DejaVu Sans","font.size":9,"svg.fonttype":"none",
                     "svg.hashsalt":"pulse-depth-comparison","pdf.fonttype":42,
                     "lines.solid_capstyle":"round","lines.dash_capstyle":"round"})
fig=plt.figure(figsize=(7.35,5.05),facecolor="white")
ink="#233941";subtle="#546769"; lower="#A65637";upper="#0F6979"
event="#F5EEE1";draw="#E4EFF0"; rule="#BAC9C7"; dash=(0,(4.2,2.2))
def label(x,y,txt,sz=8.2,color=ink,**kw):
    fig.text(x,y,txt,fontsize=sz,color=color,va=kw.pop("va","center"),**kw)
def segment(x1,y1,x2,y2,**kw):
    fig.add_artist(Line2D([x1,x2],[y1,y2],transform=fig.transFigure,**kw))
def rowaxis(bottom,height):
    ax=fig.add_axes([left,bottom,right-left,height])
    ax.set_xlim(0,1)
    ax.set_axis_off()
    return ax
def key(x,txt,col,style):
    segment(x,.950,x+.039,.950,color=col,lw=1.75,ls=style)
    label(x+.047,.950,txt,8.2)
left=.300; right=.956
def fx(x):return left+(right-left)*x
label(.032,.949,'Water-depth histories',10.2,weight='bold')
key(.307,'Constant low water',lower,'-')
key(.589,'High water followed by drawdown',upper,dash)
# Event bands are continuous across all examples, and encode timing, not a gas.
for start,end,fill in [(pulse_start,pulse_end,event),(drop_start,drop_end,draw)]:
    fig.add_artist(plt.Rectangle((fx(start),.119),fx(end)-fx(start),.727,
                      transform=fig.transFigure,ec="none",fc=fill,zorder=-5))
label(fx((pulse_start+pulse_end)/2),.863,'Applied pulse',8.1,ha='center',color=subtle)
label(fx((drop_start+drop_end)/2),.863,'Drawdown',8.1,ha='center',color=subtle)
depth=rowaxis(.764,.070)
depth.set_ylim(.42,1.93)
depth.plot(t,np.full_like(t,.65),lw=1.55,color=lower)
depth.plot(t,high_depth,lw=1.7,color=upper,ls=dash)
label(.032,.799,'Water depth',8.6,weight='bold')
# Disturbances label groups. Gas names label the response variable.
label(.032,.720,'External input',8.1,weight='bold')
label(.220,.720,'Gas',8.1,weight='bold')
label(left,.720,'Flux change from the depth-matched control',8.3,weight='bold')
segment(.03,.743,.958,.743,color=rule,lw=.65)
def bracket(upper_y,lower_y):
    x=.196
    segment(x,lower_y,x,upper_y,color="#889D9C",lw=.82)
    for yy in [lower_y,upper_y]:segment(x,yy,x+.009,yy,color="#889D9C",lw=.82)
label(.032,.602,'Heat pulse',9.4,weight='bold')
label(.032,.305,'Nutrient\naddition',9.4,weight='bold',linespacing=1.16)
bracket(.634,.570)
bracket(.437,.174)
labels=[(r'$\mathrm{CH_4}$',.601),(r'$\mathrm{CO_2}$',.410),(r'$\mathrm{N_2O}$',.183)]
for gas,y in labels:label(.220,y,gas,11.0,weight='bold')
def gasplot(bottom,height,pair,ylim):
    ax=rowaxis(bottom,height)
    ax.set_ylim(*ylim)
    ax.axhline(0,color="#94A7A6",lw=.68)
    ymax=max(np.max(np.abs(q)) for q in pair)
    for q,col,ls in zip(pair,(lower,upper),('-',dash)):
        vals=q/ymax
        ax.fill_between(t,0,vals,facecolor=col,alpha=.115,lw=0,zorder=1)
        ax.plot(t,vals,color=col,ls=ls,lw=1.7,zorder=3)
    ax.text(-.007,0,'0',ha='right',va='center',fontsize=6.6,color=subtle,
            transform=ax.get_yaxis_transform(),clip_on=False)
    return ax
def callout(ax,rate,pair,x_target,loc,txt,col):
    ix=np.argmin(np.abs(t-x_target)); ref=max(np.max(np.abs(q)) for q in pair)
    ax.annotate(txt,xy=(t[ix],rate[ix]/ref),xycoords='data',xytext=loc,textcoords='axes fraction',
                ha='left',va='center',fontsize=7.4,color=col,linespacing=1.1,clip_on=False,
                arrowprops=dict(arrowstyle='-',color=col,lw=.6,shrinkA=2,shrinkB=2,
                                connectionstyle='arc3,rad=0.10'))
ch=gasplot(.525,.163,pairs[1],(-.045,1.25))
callout(ch,ch4_high,pairs[1],t[np.argmax(ch4_high)],(.758,.81),'Release of\nstored gas',upper)
co=gasplot(.303,.164,pairs[0],(-1.15,.61))
callout(co,co2_low,pairs[0],.448,(.58,.23),'Extra carbon fixation',lower)
callout(co,co2_high,pairs[0],.395,(.58,.94),'Mineralization dominates',upper)
nn=gasplot(.119,.142,pairs[2],(-.06,1.17))
callout(nn,n2o_high,pairs[2],.461,(.585,.47),'Less N₂O reaches the air',upper)
segment(.03,.499,.958,.499,color=rule,lw=.57)
segment(left,.104,right,.104,color=rule,lw=.63)
label(right,.081,'Time →',7.7,color=subtle,ha='right')
for ext in ('pdf','svg'):
    fig.savefig(out/('Figure_3.'+ext),bbox_inches='tight',pad_inches=0.08)
fig.savefig(out/'Figure_3.png',dpi=320,bbox_inches='tight',pad_inches=0.08)
if args.preview:
    args.preview.parent.mkdir(exist_ok=True,parents=True)
    fig.savefig(args.preview,dpi=320)
plt.close(fig)
