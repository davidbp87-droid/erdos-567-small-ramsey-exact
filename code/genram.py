import itertools,sys
GRAPHS={
 'H5':(5,[(0,1),(0,2),(1,2),(1,3),(2,3),(0,4),(3,4)]),
 'K33':(6,[(i,j) for i in range(3) for j in range(3,6)]),
 'Q3':(8,[(i,i^(1<<b)) for i in range(8) for b in range(3) if i<(i^(1<<b))]),
 'K3':(3,[(0,1),(0,2),(1,2)]),
 'K4':(4,list(itertools.combinations(range(4),2))),
 'K5':(5,list(itertools.combinations(range(5),2))),
 'K6':(6,list(itertools.combinations(range(6),2))),
 'C5':(5,[(i,(i+1)%5) for i in range(5)]),
 'C7':(7,[(i,(i+1)%7) for i in range(7)]),
 'P8':(8,[(i,i+1) for i in range(7)]),
}
def copies(G,N,vid,sign):
    v,edges=GRAPHS[G]; seen=set(); out=[]
    for verts in itertools.combinations(range(N),v):
        for mp in itertools.permutations(verts):
            es=tuple(sorted(vid[tuple(sorted((mp[a],mp[b])))] for a,b in edges))
            if es in seen:continue
            seen.add(es); out.append([sign*x for x in es])
    return out
def lex(N,vid):
    pos=[vid[(i,j)] for i in range(N) for j in range(i+1,N)]
    nv=max(pos); cls=[]
    for v in range(N-1):
        q=[]
        for i in range(N):
            for j in range(i+1,N):
                a=v+1 if i==v else v if i==v+1 else i
                b=v+1 if j==v else v if j==v+1 else j
                q.append(vid[tuple(sorted((a,b)))])
        ebase=nv; nv+=len(pos)
        E=lambda t,eb=ebase: eb+t+1
        for t,(A,Q) in enumerate(zip(pos,q)):
            if A==Q:
                cls.append([E(t)] if t==0 else [-E(t-1),E(t)]); continue
            cls.append([A,-Q] if t==0 else [-E(t-1),A,-Q])
            if t>0: cls.append([-E(t),E(t-1)])
            cls.append([-E(t),-A,Q]); cls.append([-E(t),A,-Q])
            if t==0:
                cls.append([-A,-Q,E(0)]); cls.append([A,Q,E(0)])
            else:
                cls.append([-E(t-1),-A,-Q,E(t)]); cls.append([-E(t-1),A,Q,E(t)])
    return cls,nv
def gen(G,H,N,path):
    vid={};k=0
    for i in range(N):
        for j in range(i+1,N):k+=1;vid[(i,j)]=k
    cls=copies(G,N,vid,-1)+copies(H,N,vid,+1)
    lc,nv=lex(N,vid); cls+=lc
    with open(path,'w') as f:
        f.write(f"p cnf {nv} {len(cls)}\n")
        for c in cls:f.write(' '.join(map(str,c))+' 0\n')
    print(G,H,N,'vars',nv,'clauses',len(cls),flush=True)
if __name__=='__main__':
    gen(sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4])
