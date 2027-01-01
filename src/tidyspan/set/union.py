import numpy as np

def union_intervals(intervals):
    from ..merge import dec_ordered_pairs
    
    starts, ends = dec_ordered_pairs(intervals)

    if starts.size == 0:
     return starts, ends
    start = starts[1:]
    end = np.maximum.accumulate(ends[:-1])
    
    cuts = np.r_[True, start > end]
    idx = np.flatnonzero(cuts)

    out_starts = starts[idx]
    out_ends = np.maximum.reduceat(ends, idx)
    return out_starts, out_ends

