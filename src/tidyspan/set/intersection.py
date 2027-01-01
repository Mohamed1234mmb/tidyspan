import numpy as np
from tidyspan.merge import dec_ordered_pairs
import pandas as pd

def intersection_intervals(values):
    starts, ends = dec_ordered_pairs(values)
    if starts.size < 2:
        return np.empty(0, dtype=float), np.empty(0, dtype=float)

    order = np.argsort(starts, kind="mergesort")
    starts = starts[order]
    ends = ends[order]

    prev_max_end = np.maximum.accumulate(ends[:-1])
    
    inter_starts = starts[1:]
    inter_ends = np.minimum(prev_max_end, ends[1:])

    mask = inter_starts <= inter_ends
    return inter_starts[mask], inter_ends[mask]



def intersect_adjacent(starts, ends):
  starts = np.asarray(starts, dtype=float)
  ends = np.asarray(ends, dtype=float)

  pairs = np.column_stack((starts, ends))
  starts, ends = dec_ordered_pairs(pairs)

  start = np.maximum(starts[:-1], starts[1:])
  end = np.minimum(ends[:-1], ends[1:])
  valid = start <= end
  
  return pd.DataFrame({
    "start": start,
    "end": end,
    "valid": valid,
})
