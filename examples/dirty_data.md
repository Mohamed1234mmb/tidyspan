# Dirty & Mixed Interval Data

Imagine a school schedule collected from different teachers and classrooms: duplicate classes, blanks, bad words like `"null"`, flipped periods like `(15, 12)`, back-to-back touching classes, and zero-length markers like `(4, 4)`.

This guide walks through how each step cleans the sheet and what it outputs, without crashing.

## Quick school examples

### 1. Back-to-back touching periods
- Arabic: `1` to `4`
- Math: `4` to `6`
- Science: `6` to `8`

Touching periods collapse into one range `[1., 8.]`, with a span of `7.` (`8 - 1`).

### 2. Zero-length period `(4, 4)`
- Passed alone: stays as a zero-width point `[[4., 4.]]`.
- Inside an already merged range like `[1., 8.]`: absorbed with no extra row.

### 3. Flipped numbers and bad rows
- `(15, 12)` flips to `(12, 15)`.
- `(None, 4)`, `("bad", "data")`, and `("null", 9)` drop safely without errors.

---

## Full script on a raw school schedule

```python
import tidyspan
from tidyspan import (
    dec_ordered_pairs,
    dec_ordered_pairs_df,
    from_csv,
    interval_spans,
    merge_intervals,
    union_intervals,
)

school_periods = [
    (1, 5), (1, 5), (2, 8), (10, 20), (10, 20),
    (None, 4), (3, None), ("null", 9), (7, "null"), ("bad", "data"),
    (15, 12), (25, 30), (25, 30), (100, 200), (50, 60),
    (None, None), ("null", "null"), (8, 8), (40, 45), (2, 8),
    (90, 95), (12, 5), (33, 37), (60, 70), (1, 5),
]

touching_chain = [(1, 4), (4, 6), (6, 8)]
zero_point = [(4, 4)]

df = dec_ordered_pairs(school_periods)
df2 = dec_ordered_pairs_df(school_periods)
u_starts, u_ends = union_intervals(school_periods)
merged = tidyspan.merge_intervals(school_periods)
spans = interval_spans(school_periods)

chain_merged = merge_intervals(touching_chain)
chain_spans = interval_spans(touching_chain)
zero_merged = merge_intervals(zero_point)

csv_data = """start,end
1,5
2,8
null,9
15,12
50,60
60,70
"""
df_csv = from_csv(csv_data, start_col="start", end_col="end")

print("df:", df)
print("df2:")
print(df2)
print("union_starts:", u_starts)
print("union_ends:", u_ends)
print("merge_intervals:")
print(merged)
print("interval_spans:")
print(spans)
print("chain_merged:", chain_merged)
print("chain_spans:", chain_spans)
print("zero_merged:", zero_merged)
print("from_csv:")
print(df_csv)
```

## Output

```text
df: (array([  1.,   2.,   8.,  10.,  25.,  33.,  40.,  50.,  60.,  90., 100.]), array([  5.,   8.,   8.,  20.,  30.,  37.,  45.,  60.,  70.,  95., 200.]))

df2:
     start    end
0     1.0    5.0
1     2.0    8.0
2     8.0    8.0
3    10.0   20.0
4    25.0   30.0
5    33.0   37.0
6    40.0   45.0
7    50.0   60.0
8    60.0   70.0
9    90.0   95.0
10  100.0  200.0

union_starts: [  1.  10.  25.  33.  40.  50.  90. 100.]

union_ends: [  8.  20.  30.  37.  45.  70.  95. 200.]

merge_intervals:
[[  1.   8.]
 [ 10.  20.]
 [ 25.  30.]
 [ 33.  37.]
 [ 40.  45.]
 [ 50.  70.]
 [ 90.  95.]
 [100. 200.]]

interval_spans:
[[  1.   8.   7.]
 [ 10.  20.  10.]
 [ 25.  30.   5.]
 [ 33.  37.   4.]
 [ 40.  45.   5.]
 [ 50.  70.  20.]
 [ 90.  95.   5.]
 [100. 200. 100.]]

chain_merged:
[[1. 8.]]

chain_spans:
[[1. 8. 7.]]

zero_merged:
[[4. 4.]]

from_csv:
     start    end
0     1.0    5.0
1     2.0    8.0
2    12.0   15.0
3    50.0   60.0
4    60.0   70.0
```

## What happened step by step

- `dec_ordered_pairs` and `dec_ordered_pairs_df`: dropped `None` and invalid strings, normalized flipped pairs, and kept `(8, 8)` visible at this stage.

- `union_intervals`: split the merged ranges into start and end arrays.

- `merge_intervals`: merged overlapping and touching ranges (such as `50`–`60` and `60`–`70` into `50`–`70`) and sorted them.

- `interval_spans`: appended the length column alongside start and end (for example `[[1., 8., 7.]]`).

- `chain_merged` and `chain_spans`: showed `(1, 4), (4, 6), (6, 8)` collapsing into `[[1., 8.]]` with span `7.`.

- `zero_merged`: showed `(4, 4)` staying `[[4., 4.]]` when passed on its own.

- `from_csv`: parsed the CSV text and removed the row containing `null`.