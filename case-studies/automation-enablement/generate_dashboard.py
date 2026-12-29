"""Generate a reproducible, synthetic workflow performance dataset and dashboard."""
import csv
from pathlib import Path
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib.font_manager import FontProperties

ROOT=Path(__file__).parent
rows=[
 ["INV","Inventory exception follow-up",1200,18,7,108,36,1080],
 ["ACC","Associate access requests",800,14,5,72,24,704],
 ["EQP","Equipment issue escalation",480,16,6,48,14,408],
 ["TASK","Task completion checks",1000,10,4,80,30,900],
 ["VEN","Vendor document review",360,22,12,43,18,270],
 ["REC","Recognition approvals",240,12,5,19,7,216],
]
fields=["WorkflowID","Workflow","CompletedRequests","BaselineMinutes","CurrentMinutes","BaselineExceptions","CurrentExceptions","AutomationRequests"]
with (ROOT/"workflow_metrics.csv").open("w",newline="",encoding="utf-8") as f:
 w=csv.writer(f);w.writerow(fields);w.writerows(rows)
backlog=[
 ["New-hire onboarding","HR / IT",5,4,2,"Pilot next","Reduce duplicate entry; confirm role matrix"],
 ["Store checklist exceptions","Store operations",4,5,2,"Pilot next","High volume; owners and criteria available"],
 ["Inventory approval handoff","Merchandising",5,3,3,"Discovery","Validate escalation and data ownership"],
 ["Vendor portal intake","Procurement",3,3,4,"Hold for controls","Review third-party data and connector policy"],
]
with (ROOT/"opportunity_backlog.csv").open("w",newline="",encoding="utf-8") as f:
 w=csv.writer(f);w.writerow(["Opportunity","ProcessOwner","BusinessValue1to5","Feasibility1to5","Risk1to5","Stage","NextAction"]);w.writerows(backlog)
volume=sum(r[2] for r in rows)
hours=sum(r[2]*(r[3]-r[4]) for r in rows)/60
baseline=sum(r[2]*r[3] for r in rows)/volume
current=sum(r[2]*r[4] for r in rows)/volume
base_err=sum(r[5] for r in rows)/volume
cur_err=sum(r[6] for r in rows)/volume
adoption=sum(r[7] for r in rows)/volume
score=lambda r: .5*r[2]+.3*r[3]+.2*(6-r[4])
assert volume==4080 and abs(hours-608)<1e-7
assert all(r[7]<=r[2] and r[5]<=r[2] and r[6]<=r[2] for r in rows)
print(f"Requests {volume}, modeled hours {hours}, baseline {baseline}, current {current}, baseline exceptions {base_err}, current exceptions {cur_err}, adoption {adoption}")
# Design: Power BI-style report preview; synthetic data prominent.
BG="#F3F5F8"; WHITE="#FFFFFF"; DARK="#1B2835"; MUTED="#536578"; TEAL="#067B79"; ORANGE="#C96F16"; LIGHT="#DCE5EA"; BLUE="#285C87"
fig=plt.figure(figsize=(14.6,9.0),dpi=140,facecolor=BG)
fig.text(.035,.947,"AUTOMATION & ENABLEMENT",fontsize=23,fontweight="bold",color=DARK)
fig.text(.036,.91,"Business impact dashboard  |  Leadership review  •  Illustrative monthly scenario",fontsize=12,color=MUTED)
fig.text(.965,.949,"SYNTHETIC DEMO",fontsize=11,fontweight="bold",color="#943B09",ha="right",bbox=dict(boxstyle="round,pad=.45",fc="#FFF0DA",ec="#F2C68F"))
fig.text(.965,.911,"Illustrative only · not employer results",fontsize=10,ha="right",color=MUTED)
def card(x,w,label,value,caption):
 ax=fig.add_axes([x,.744,w,.135]); ax.axis("off")
 ax.add_patch(FancyBboxPatch((.008,.025),.984,.95,boxstyle="round,pad=.01,rounding_size=.045",facecolor=WHITE,edgecolor=LIGHT,linewidth=1,transform=ax.transAxes))
 ax.text(.065,.76,label,fontsize=10.5,color=MUTED,transform=ax.transAxes,fontweight="medium")
 ax.text(.065,.40,value,fontsize=26,color=DARK,transform=ax.transAxes,fontweight="bold")
 ax.text(.065,.13,caption,fontsize=9.2,color=TEAL,transform=ax.transAxes)
card(.035,.22,"COMPLETED REQUESTS",f"{volume:,}","6 example workflows")
card(.270,.22,"MODELED STAFF HOURS SAVED",f"{hours:,.0f} h",f"{(1-current/baseline):.0%} reduction in weighted minutes")
card(.505,.22,"EXCEPTION RATE",f"{cur_err:.1%}",f"{base_err:.1%} baseline  |  {(base_err-cur_err)*100:.1f} pp lower")
card(.740,.225,"AUTOMATION ADOPTION",f"{adoption:.1%}",f"{sum(r[7] for r in rows):,} of {volume:,} completed")
def panel(x,y,w,h,title,subtitle):
 ax=fig.add_axes([x,y,w,h]);ax.axis("off")
 ax.add_patch(FancyBboxPatch((.005,.01),.99,.98,boxstyle="round,pad=.006,rounding_size=.025",facecolor=WHITE,edgecolor=LIGHT,linewidth=1,transform=ax.transAxes))
 ax.text(.035,.84 if h < .3 else .93,title,fontsize=13,fontweight="bold",color=DARK,transform=ax.transAxes)
 ax.text(.035,.72 if h < .3 else .87,subtitle,fontsize=9.5,color=MUTED,transform=ax.transAxes)
 return ax
panel(.035,.315,.56,.415,"Where time is returned","Baseline vs. current average active handling minutes per request")
ax=fig.add_axes([.245,.35,.315,.31],facecolor=WHITE)
order=sorted(rows,key=lambda r:(r[3]-r[4])*r[2],reverse=True)
ys=list(range(len(order)))
ax.barh([y+.17 for y in ys],[r[3] for r in order],height=.3,color="#B9C7D6",label="Baseline")
ax.barh([y-.17 for y in ys],[r[4] for r in order],height=.3,color=TEAL,label="Current")
ax.set_yticks(ys,[r[1] for r in order],fontsize=10,color=DARK)
ax.tick_params(axis="y",length=0,pad=8)
ax.tick_params(axis="x",colors=MUTED,labelsize=9,length=0)
ax.invert_yaxis();ax.set_xlim(0,25);ax.set_xticks([0,5,10,15,20,25]);ax.xaxis.grid(True,color="#E8EDF1")
ax.set_axisbelow(True)
for sp in ax.spines.values():sp.set_visible(False)
ax.legend(loc="lower right",bbox_to_anchor=(1.04,1.01),frameon=False,ncol=2,fontsize=9)
panel(.61,.315,.355,.415,"Priority intake pipeline","Score = 50% value + 30% feasibility + 20% inverse risk")
a=fig.add_axes([.63,.345,.315,.306]);a.axis("off")
sorted_bl=sorted(backlog,key=score,reverse=True)
for i,r in enumerate(sorted_bl):
 y=.84-i*.23
 a.text(.01,y,r[0],fontsize=10.6,fontweight="bold",color=DARK,transform=a.transAxes)
 a.text(.01,y-.105,r[1]+"  •  "+r[5],fontsize=9,color=MUTED,transform=a.transAxes)
 a.text(.97,y,f"{score(r):.1f}/5",fontsize=11,fontweight="bold",ha="right",color=TEAL if r[5]=="Pilot next" else ORANGE,transform=a.transAxes)
 if i<3:a.plot([.01,.97],[y-.159,y-.159],color="#E7ECEF",transform=a.transAxes,linewidth=.8)
panel(.035,.082,.93,.215,"Management actions","Turn data into the next operational decision; investigate, validate, and adjust.")
a=fig.add_axes([.055,.102,.887,.13]);a.axis("off")
actions=[("01  PRIORITIZE",f"Inventory follow-up accounts for {1200*11/60:.0f} modeled hours.","Confirm owner and baseline before expanding."),
("02  VALIDATE",f"Exceptions fell from {base_err:.1%} to {cur_err:.1%} in this scenario.","Review failed runs, rework and access controls."),
("03  SUSTAIN",f"{adoption:.1%} of completed requests used automation.","Target training and measure adoption again.")]
for i,(h,l,m) in enumerate(actions):
 x=.012+i*.333
 a.text(x,.79,h,fontsize=10.5,color=BLUE,fontweight="bold",transform=a.transAxes)
 a.text(x,.51,l,fontsize=9.7,color=DARK,transform=a.transAxes)
 a.text(x,.26,m,fontsize=9.4,color=MUTED,transform=a.transAxes)
 if i<2:a.plot([x+.315,x+.315],[.05,.85],color=LIGHT,transform=a.transAxes)
fig.text(.036,.036,"DEMO ONLY  •  Synthetic matched-volume comparison  •  Hours are modeled capacity, not actual savings or realized budget reduction.",fontsize=9.7,color=MUTED)
fig.savefig(ROOT/"business-impact-dashboard.png",dpi=150,bbox_inches=None,facecolor=BG)
plt.close(fig)
