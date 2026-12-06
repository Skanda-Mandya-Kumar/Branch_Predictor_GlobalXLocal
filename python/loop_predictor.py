class LoopPredictor:
    def __init__(self):
        self.entries={}
    def predict(self,pc,fallback):
        trip,count,confidence=self.entries.get(pc,(0,0,0))
        return count<trip if confidence>=2 and trip else fallback
    def update(self,pc,taken):
        trip,count,confidence=self.entries.get(pc,(0,0,0))
        if taken:count+=1
        else:
            confidence=min(3,confidence+1) if count==trip else 0
            trip,count=count,0
        self.entries[pc]=(trip,count,confidence)
