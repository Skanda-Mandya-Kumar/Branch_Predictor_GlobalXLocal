def estimate(branches,misses,instructions,base_ipc=2.0,penalty=15):
    if not 0<=misses<=branches<=instructions or instructions<=0 or base_ipc<=0 or penalty<0: raise ValueError("invalid metrics")
    cycles=instructions/base_ipc+misses*penalty
    return {"mpki":1000*misses/instructions,"estimated_ipc":instructions/cycles,"estimated_cycles":cycles}
