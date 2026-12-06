from spec_history import SpecHistory
from btb import BTB
class Frontend:
    """Ordered resolution, speculative Gshare direction and BTB target lookup."""
    def __init__(self,bits=8,width=4):
        if not 1<=bits<=20 or width<1:raise ValueError("geometry")
        self.h=SpecHistory(bits);self.pht=[1]*(1<<bits);self.btb=BTB()
        self.width=width;self.pending={};self.misses=0;self.resolved=0
    def fetch(self,pcs):
        result=[]
        for pc in pcs[:self.width]:
            idx=((pc>>2)^self.h.history)&self.h.mask
            taken=self.pht[idx]>=2;target=self.btb.lookup(pc) if taken else None
            tag=self.h.predict(taken);self.pending[tag]=(pc,idx,taken)
            result.append((tag,taken,target))
        return result
    def resolve(self,tag,actual,target=None):
        pc,idx,pred=self.pending[tag]
        killed=self.h.resolve(tag,actual)
        del self.pending[tag]
        for k in killed:del self.pending[k]
        self.pht[idx]=max(0,min(3,self.pht[idx]+(1 if actual else -1)))
        if actual and target is not None:self.btb.update(pc,target)
        self.resolved+=1;self.misses+=pred!=actual
        return killed
