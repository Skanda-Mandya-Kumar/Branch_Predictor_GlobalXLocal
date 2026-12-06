class Perceptron:
    def __init__(self,entries=128,history=24):
        if min(entries,history)<1:raise ValueError("geometry")
        self.w=[[0]*(history+1) for _ in range(entries)]
        self.h=[-1]*history; self.theta=int(1.93*history+14)
    def predict(self,pc):
        i=(pc>>2)%len(self.w); x=[1]+self.h
        y=sum(a*b for a,b in zip(self.w[i],x))
        return y>=0,(i,x,y)
    def update(self,token,taken):
        i,x,y=token; t=1 if taken else -1
        if (y>=0)!=taken or abs(y)<=self.theta:
            self.w[i]=[max(-127,min(127,a+t*b)) for a,b in zip(self.w[i],x)]
        self.h=[t]+self.h[:-1]
