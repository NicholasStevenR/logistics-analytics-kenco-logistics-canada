"""Kenco Logistics Canada -- Project 1: Shipment Volume & OTD | Chart A | Seed 1156"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, matplotlib.patches as mpatches
import numpy as np, os
NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"
rng = np.random.default_rng(1156)
months_24 = ["Jan Y1","Feb Y1","Mar Y1","Apr Y1","May Y1","Jun Y1","Jul Y1","Aug Y1","Sep Y1","Oct Y1","Nov Y1","Dec Y1",
             "Jan Y2","Feb Y2","Mar Y2","Apr Y2","May Y2","Jun Y2","Jul Y2","Aug Y2","Sep Y2","Oct Y2","Nov Y2","Dec Y2"]
x24 = np.arange(24)
volumes = np.array([int(455 + 2.4*i + rng.normal(0,10)) for i in range(24)])
otd = np.array([min(99, 91.3 - 4.1*np.exp(-i/6) + rng.normal(0,0.4)) for i in range(24)])
otd[8]=87.1; otd[20]=87.8
fig,(ax1,ax2)=plt.subplots(1,2,figsize=(11.5,4)); fig.patch.set_facecolor(LGREY)
for ax in [ax1,ax2]: ax.set_facecolor(LGREY)
bar_colors=[TEAL if i<12 else NAVY for i in range(24)]
ax1.bar(x24,volumes,color=bar_colors,alpha=0.85,edgecolor='white',linewidth=0.5)
ax1.set_title("Monthly Shipment Volume -- Kenco Logistics Canada",color=NAVY,fontweight='bold',fontsize=10)
ax1.set_xlabel("Month",color=SLATE); ax1.set_ylabel("Shipments",color=SLATE)
ax1.set_xticks(x24[::3]); ax1.set_xticklabels([months_24[i] for i in range(0,24,3)],rotation=30,ha='right',fontsize=7)
ax1.tick_params(colors=SLATE)
ax1.legend(handles=[mpatches.Patch(color=TEAL,label='Year 1'),mpatches.Patch(color=NAVY,label='Year 2')],fontsize=8)
for spine in ax1.spines.values(): spine.set_color('#CCCCCC')
ax2.plot(x24,otd,color=AMBER,marker='o',markersize=3,linewidth=1.8,label='OTD Rate')
ax2.axhline(90,color=RED,linestyle='--',linewidth=1.2,label='90% Target')
ax2.fill_between(x24,otd,90,where=(otd<90),alpha=0.15,color=RED)
ax2.set_title("On-Time Delivery Rate (%)",color=NAVY,fontweight='bold',fontsize=10)
ax2.set_xlabel("Month",color=SLATE); ax2.set_ylabel("OTD (%)",color=SLATE)
ax2.set_xticks(x24[::3]); ax2.set_xticklabels([months_24[i] for i in range(0,24,3)],rotation=30,ha='right',fontsize=7)
ax2.annotate("Sep Y1\n87.1%",xy=(8,otd[8]),xytext=(6,85.9),fontsize=7,color=RED,arrowprops=dict(arrowstyle='->',color=RED,lw=0.8))
ax2.annotate("Sep Y2\n87.8%",xy=(20,otd[20]),xytext=(21.5,86.6),fontsize=7,color=TEAL,arrowprops=dict(arrowstyle='->',color=TEAL,lw=0.8))
ax2.legend(fontsize=8); ax2.tick_params(colors=SLATE)
for spine in ax2.spines.values(): spine.set_color('#CCCCCC')
plt.tight_layout(pad=1.5)
out=os.path.join(os.path.dirname(__file__),"chart_p1.png")
plt.savefig(out,dpi=150,bbox_inches='tight',facecolor=LGREY); plt.close(); print(f"Saved: {out}")
