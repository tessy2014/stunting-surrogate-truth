import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
# nodes copied from F7_surrogate_tree_RF_top.png (outputs_paper6_v2)
N = {  # id: (split, samples %, class, majority share)
 0:("height ≤ 93.95 cm",100.0,"normal",0.554),
 1:("age ≤ 36.5 mo",58.9,"normal",0.435), 2:("age ≤ 26.5 mo",41.1,"normal",0.726),
 3:("height ≤ 81.55 cm",48.6,"normal",0.498), 4:("height ≤ 85.75 cm",10.3,"severely stunted",0.503),
 5:("height ≤ 97.05 cm",3.1,"tall",0.755), 6:("height ≤ 117.75 cm",38.0,"normal",0.765),
 7:("age ≤ 21.5 mo",31.8,"normal",0.383), 8:("age ≤ 18.5 mo",16.8,"normal",0.715),
 9:("age ≤ 37.5 mo",1.8,"severely stunted",0.933), 10:("age ≤ 49.5 mo",8.5,"stunted",0.422),
 11:("age ≤ 23.5 mo",1.7,"tall",0.582), 12:("height ≤ 98.25 cm",1.4,"tall",0.972),
 13:("age ≤ 38.5 mo",34.4,"normal",0.804), 14:("height ≤ 122.35 cm",3.5,"tall",0.615)}
COL={"severely stunted":"#e6955a","stunted":"#f3d3a6","normal":"#9cc7ea","tall":"#e3a6e6"}
fig,ax=plt.subplots(figsize=(16,6.2)); ax.axis("off")
pos={}
for lvl,ids in enumerate([[0],[1,2],[3,4,5,6],list(range(7,15))]):
    for k,i in enumerate(ids):
        pos[i]=((k+0.5)/len(ids), 1-lvl*0.27)
for i,(x,y) in pos.items():
    if i<7:
        for c,lab in ((2*i+1,"yes"),(2*i+2,"no")):
            xc,yc=pos[c]; ax.annotate("",xy=(xc,yc+0.07),xytext=(x,y-0.07),arrowprops=dict(arrowstyle="-|>",lw=1,color="0.3"))
            if i==0: ax.text((x+xc)/2+(-0.02 if lab=="yes" else 0.02),(y+yc)/2,lab,fontsize=12,ha="center",color="0.3")
    else:
        for dx in (-0.025,0.025):
            ax.annotate("",annotation_clip=False,xy=(x+dx,y-0.14),xytext=(x,y-0.07),arrowprops=dict(arrowstyle="-|>",lw=0.8,color="0.5"))
            ax.text(x+dx,y-0.16,"(…)",ha="center",va="top",fontsize=10,color="0.4")
    s,p,c,m=N[i]
    ax.text(x,y,f"{s}\n{p:.1f}% of records\n{c} ({m:.2f})",ha="center",va="center",fontsize=12 if i<7 else 10.5,
            bbox=dict(boxstyle="round,pad=0.35",fc=COL[c],ec="0.3",lw=0.8))
ax.set_xlim(0,1); ax.set_ylim(0.0,1.08)
h=[plt.Rectangle((0,0),1,1,fc=COL[k],ec="0.3") for k in COL]
ax.legend(h,list(COL),loc="lower center",ncol=4,frameon=False,fontsize=12,bbox_to_anchor=(0.5,-0.08))
plt.tight_layout(); plt.savefig("F_tree_top.png",dpi=250,bbox_inches="tight")
