# Dirty & Mixed Interval Data

This is a raw school schedule sheet with repeats, blanks, bad words, and flipped numbers. Here you see what every step outputs in order.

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

data_many = [
    (1, 5), (1, 5), (2, 8), (10, 20), (10, 20),
    (None, 4), (3, None), ("null", 9), (7, "null"), ("bad", "data"),
    (15, 12), (25, 30), (25, 30), (100, 200), (50, 60),
    (None, None), ("null", "null"), (8, 8), (40, 45), (2, 8),
    (90, 95), (12, 5), (33, 37), (60, 70), (1, 5),
]

df = dec_ordered_pairs(data_many)
df2 = dec_ordered_pairs_df(data_many)

u_starts, u_ends = union_intervals(data_many)
merged = tidyspan.merge_intervals(data_many)

spans = interval_spans(data_many)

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
print("from_csv:")
print(df_csv)

```
## Output

```text
df (array([  1.,   2.,   8.,  10.,  25.,  33.,  40.,  50.,  60.,  90., 100.]), array([  5.,   8.,   8.,  20.,  30.,  37.,  45.,  60.,  70.,  95., 200.]))

df2     start    end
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
```