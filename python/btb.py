class BTB:
    def __init__(self,sets=64,ways=4):
        if min(sets,ways)<1: raise ValueError("geometry")
        self.rows=[{} for _ in range(sets)]; self.ways=ways
    def lookup(self,pc):
        row=self.rows[(pc>>2)%len(self.rows)]
        if pc not in row:return None
        target=row.pop(pc); row[pc]=target; return target
    def update(self,pc,target):
        row=self.rows[(pc>>2)%len(self.rows)]
        row.pop(pc,None); row[pc]=target
        if len(row)>self.ways: del row[next(iter(row))]
