from predictor import train
class Tagged:
    """Educational tagged geometric history predictor, not full TAGE."""
    def __init__(self,entries=128,lengths=(4,8,16,32)):
        if entries<1 or not lengths or min(lengths)<1:raise ValueError("geometry")
        self.n=entries;self.lengths=lengths;self.h=0
        self.base=[1]*entries;self.tables=[{} for _ in lengths]
    def predict(self,pc):
        keys=[]; provider=-1; taken=self.base[(pc>>2)%self.n]>=2
        for j,l in enumerate(self.lengths):
            h=self.h&((1<<l)-1); idx=((pc>>2)^h)%self.n; tag=((pc>>2)^(h*31))&65535
            keys.append((idx,tag)); e=self.tables[j].get(idx)
            if e and e[0]==tag:provider=j;taken=e[1]>=2
        return taken,(pc,keys,provider,taken)
    def update(self,token,actual):
        pc,keys,p,pred=token;i=(pc>>2)%self.n
        self.base[i]=train(self.base[i],actual)
        if p>=0:
            idx,tag=keys[p];self.tables[p][idx]=(tag,train(self.tables[p][idx][1],actual))
        if pred!=actual and p+1<len(keys):
            idx,tag=keys[p+1];self.tables[p+1][idx]=(tag,2 if actual else 1)
        self.h=((self.h<<1)|int(actual))&((1<<max(self.lengths))-1)
