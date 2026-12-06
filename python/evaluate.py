import argparse
from predictor import Predictor
from trace_generator import loop,correlated,random_trace
def main():
    a=argparse.ArgumentParser()
    a.add_argument("--bits",type=int,default=8)
    a.add_argument("--count",type=int,default=1000)
    a.add_argument("--warmup",type=int,default=100)
    a.add_argument("--trace",choices=["loop","correlated","random"],default="loop")
    args=a.parse_args()
    if not 0<=args.warmup<args.count: a.error("invalid warmup/count")
    trace=list({"loop":loop,"correlated":correlated,"random":random_trace}[args.trace](args.count))
    if len(trace)<=args.warmup: a.error("empty measured trace")
    print("predictor,branches,misses,accuracy")
    for mode in ("bimodal","local","global","gshare","tournament"):
        p=Predictor(mode,args.bits); misses=0
        for i,(pc,t) in enumerate(trace):
            x=p.predict(pc)
            if i>=args.warmup: misses+=x.taken!=t
            p.update(x,t)
        n=len(trace)-args.warmup
        print(f"{mode},{n},{misses},{1-misses/n:.6f}")
if __name__=="__main__": main()
