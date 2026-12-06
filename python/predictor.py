from dataclasses import dataclass

def train(c,t): return min(3,c+1) if t else max(0,c-1)

@dataclass(frozen=True)
class Prediction:
    pc:int
    local:int
    glob:int
    l:bool
    g:bool
    taken:bool

class Predictor:
    def __init__(self,mode="tournament",bits=8):
        if mode not in ("bimodal","local","global","gshare","tournament") or not 1<=bits<=20: raise ValueError("configuration")
        self.mode=mode; self.mask=(1<<bits)-1; self.ghr=0
        n=self.mask+1
        self.lht=[0]*n
        self.bim=[1]*n; self.lp=[1]*n; self.gp=[1]*n; self.chooser=[1]*n
    def predict(self,pc):
        p=(pc>>2)&self.mask; l=self.lht[p]
        g=self.ghr if self.mode=="global" else p^self.ghr
        a=self.lp[l]>=2; b=self.gp[g]>=2
        t={"bimodal":self.bim[p]>=2,"local":a,"global":b,"gshare":b,"tournament":b if self.chooser[p]>=2 else a}[self.mode]
        return Prediction(p,l,g,a,b,t)
    def update(self,x,actual):
        for table,index in ((self.bim,x.pc),(self.lp,x.local),(self.gp,x.glob)):
            table[index]=train(table[index],actual)
        if x.l!=x.g: self.chooser[x.pc]=train(self.chooser[x.pc],x.g==actual)
        self.lht[x.pc]=((self.lht[x.pc]<<1)|int(actual))&self.mask
        self.ghr=((self.ghr<<1)|int(actual))&self.mask
