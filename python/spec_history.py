class SpecHistory:
    def __init__(self,bits=8):
        if not 1<=bits<=64:raise ValueError("bits")
        self.mask=(1<<bits)-1; self.history=0; self.pending=[]; self.serial=0
    def predict(self,taken):
        tag=self.serial;self.serial+=1
        self.pending.append((tag,self.history,taken))
        self.history=((self.history<<1)|int(taken))&self.mask
        return tag
    def resolve(self,tag,actual):
        if not self.pending or self.pending[0][0]!=tag:raise ValueError("resolve in order")
        _,old,pred=self.pending.pop(0)
        if pred!=actual:
            squashed=[x[0] for x in self.pending];self.pending.clear()
            self.history=((old<<1)|int(actual))&self.mask
            return squashed
        return []
