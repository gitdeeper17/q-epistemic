import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import Rectangle, Circle, Ellipse
fig=plt.figure(figsize=(8.27,11.69));fig.patch.set_facecolor("#EEF5F0")
ax=fig.add_axes([0,0,1,1]);ax.set_xlim(0,8.27);ax.set_ylim(0,11.69);ax.axis("off")
rng=np.random.default_rng(25484738)
def band(y):
    for x in np.arange(0.55,7.8,0.52):
        ax.add_patch(Circle((x,y),0.15,fc="none",ec="#A9CDBB",lw=0.9))
        ax.add_patch(Ellipse((x,y),0.30,0.09,fc="none",ec="#C9B88A",lw=0.7))
        ax.plot([x,x+0.1],[y,y+0.1],c="#7FAE96",lw=0.9)
band(11.12);band(0.55)
for x in np.arange(0.8,7.6,0.55):
    for y in np.arange(1.2,10.6,0.55): ax.plot(x,y,".",c="#DCE9E0",ms=1.6)
ax.add_patch(Rectangle((0.3,0.3),7.67,11.09,fc="none",ec="#2B6B57",lw=0.9))
ax.add_patch(Rectangle((0.34,0.34),7.59,11.01,fc="none",ec="#C9A24E",lw=0.4))
fig.savefig("bg.png",dpi=110)
