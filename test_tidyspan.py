import numpy as np
import pandas as pd
from tidyspan.set.intersection import intersect_adjacent, intersection_intervals
from tidyspan.set.jac import jac

raw = pd.read_csv("NYC.csv", usecols=["pickup_datetime", "dropoff_datetime"]).dropna()
starts = pd.to_datetime(raw["pickup_datetime"]).dt.as_unit("ns").to_numpy(dtype="int64")
ends = pd.to_datetime(raw["dropoff_datetime"]).dt.as_unit("ns").to_numpy(dtype="int64")
intervals = np.column_stack([starts, ends])

inter_s, inter_e = intersection_intervals(intervals)
adj = intersect_adjacent(starts, ends)
mid = len(intervals) // 2

assert len(intervals) == 1458644
assert len(inter_s) == 1458586
assert int(adj["valid"].sum()) == 1456166
assert jac(intervals[:1000], intervals[:1000], decimals=6) == 1.0
assert jac(intervals[:mid], intervals[mid:], decimals=6) == 0.999791