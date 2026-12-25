import itertools, sys
from pysat.solvers import Glucose4
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def graph(k):
    V=["w"]; E=[]
    for i in (1,2):
        a,b,c,q,x,y=[f"{n}{i}" for n in "abcqxy"]
        V+= [a,b,c,q,x,y]
        E+= [(a,b),(a,c),(b,c),(a,q),(b,q),(q,"w"),(b,"w"),(x,a),(x,c),(y,b),(y,c)]
    pend={"w":k-2}
    for i in (1,2):
        pend[f"a{i}"]=k-2; pend[f"c{i}"]=k-2; pend[f"b{i}"]=k-3
    for h,n in pend.items():
        for j in range(n):
            p=f"p_{h}_{j}"; V.append(p); E.append((h,p))
    return V,E

def solve(k,ncol):
    V,E=graph(k)
    var=lambda e,c: e*ncol+c+1
    s=Glucose4()
    for e in range(len(E)):
        s.add_clause([var(e,c) for c in range(ncol)])
        for c1,c2 in itertools.combinations(range(ncol),2): s.add_clause([-var(e,c1),-var(e,c2)])
    for v in V:
        inc=[e for e,(p,q) in enumerate(E) if v in (p,q)]
        for c in range(ncol):
            for r in range(len(inc)+1):
                if r==0 or r%k==1: continue
                for S in itertools.combinations(inc,r):
                    s.add_clause([-var(e,c) for e in S]+[var(e,c) for e in inc if e not in S])
    if not s.solve(): return None
    m=set(x for x in s.get_model() if x>0)
    return {E[e]:c for e in range(len(E)) for c in range(ncol) if var(e,c) in m}

for k in (3,4,5):
    V,E=graph(k)
    print(k,"vertices",len(V),"=7k-3?",len(V)==7*k-3,"edges",len(E),"=7k+6?",len(E)==7*k+6,
          "k+1 colours:", "possible" if solve(k,k+1) else "impossible",
          "| k+2 colours:", "possible" if solve(k,k+2) else "impossible")

k=3; V,E=graph(k); col=solve(k,k+2)
pos={"w":(0,0)}
for i,s in ((1,-1),(2,1)):
    pos[f"b{i}"]=(s*2.2,0.0); pos[f"q{i}"]=(s*1.3,1.7); pos[f"a{i}"]=(s*3.3,2.2)
    pos[f"c{i}"]=(s*4.4,0.0); pos[f"x{i}"]=(s*5.0,1.9); pos[f"y{i}"]=(s*3.3,-1.7)
off={"w":(0,-1.3),"a1":(-0.3,1.2),"a2":(0.3,1.2),"c1":(-1.2,-0.6),"c2":(1.2,-0.6)}
for v in V:
    if v.startswith("p_"):
        h=v.split("_")[1]; x,y=pos[h]; dx,dy=off[h]; pos[v]=(x+dx,y+dy)
pal=["#2a78d6","#eb6a00","#1baa6b","#8a4fd1","#d13b5c"]
fig,ax=plt.subplots(figsize=(10,4.6),dpi=160)
for (u,v),c in col.items():
    ax.plot([pos[u][0],pos[v][0]],[pos[u][1],pos[v][1]],color=pal[c],lw=3.2,solid_capstyle="round",zorder=1)
for v in V:
    x,y=pos[v]
    if v.startswith("p_"):
        ax.scatter([x],[y],s=40,color="white",edgecolor="#444",lw=1.2,zorder=2)
    else:
        ax.scatter([x],[y],s=420,color="white",edgecolor="#222",lw=1.5,zorder=2)
        lab=v if v=="w" else f"${v[0]}_{v[1]}$"
        ax.text(x,y,lab,ha="center",va="center",fontsize=11,zorder=3)
for c in range(5):
    ax.plot([],[],color=pal[c],lw=3.2,label=f"colour {c+1}")
ax.legend(loc="lower center",ncol=5,frameon=False,bbox_to_anchor=(0.5,-0.12),fontsize=9)
ax.set_title("The graph $G_k$ for $k = 3$ (18 vertices, 27 edges) with a valid 1 mod 3 edge colouring in $k+2 = 5$ colours.\n"
             "At every vertex each colour appears 0, 1 or 4 times. No such colouring exists with 4 colours.",fontsize=10)
ax.set_aspect("equal"); ax.axis("off"); fig.tight_layout()
fig.savefig("Gk-k3.png",bbox_inches="tight",facecolor="white"); fig.savefig("Gk-k3.svg",bbox_inches="tight",facecolor="white")
# verify colouring independently
from collections import Counter
ok=True
for v in V:
    cnt=Counter(c for (p,q),c in col.items() if v in (p,q))
    ok&=all(n%k==1 for n in cnt.values())
print("colouring verified:",ok, "colours used:",len(set(col.values())))
