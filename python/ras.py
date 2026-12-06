class RAS:
    def __init__(self,depth=16):
        if depth<1:raise ValueError("depth")
        self.depth=depth; self.stack=[]
    def push(self,address):
        self.stack.append(address)
        if len(self.stack)>self.depth:self.stack.pop(0)
    def pop(self):return self.stack.pop() if self.stack else None
    def checkpoint(self):return tuple(self.stack)
    def restore(self,snapshot):self.stack=list(snapshot)
