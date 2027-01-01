# process_csv_intervals

In a school, class and duty schedules submitted by different teachers often arrive in CSV files with overlapping periods, back-to-back slots, or messy rows. This function reads the interval columns and returns a raw NumPy array without merging, so you can inspect the teachers' periods first and see why each later step produces its result.

```python
import tidyspan

raw = tidyspan.process_csv_intervals("teachers_periods.csv", start_col="start", end_col="end")
print(type(raw))
print(raw)
```

## Output

```text
<class 'numpy.ndarray'>
[[ 1.  4.]
 [ 3.  6.]
 [ 8. 10.]
 [10. 12.]]
```

---

## Simple examples

### 1. Clean periods from one teacher

```python
import tidyspan

raw = tidyspan.process_csv_intervals("math_teacher.csv", start_col="start", end_col="end")
print(raw)
```

```text
[[ 8. 10.]
 [10. 12.]
 [13. 15.]]
```

Each entry stays as a raw NumPy row so you can audit the teacher's periods before merging.

### 2. Why merging happens in a separate step

```python
import tidyspan

raw = tidyspan.process_csv_intervals("teachers_periods.csv", start_col="start", end_col="end")
merged = tidyspan.merge_intervals(raw)
print(merged)
```

```text
[[ 1.  6.]
 [ 8. 12.]]
```

One teacher logged periods 1 to 4 and another logged 3 to 6, which overlap, so `merge_intervals` combines them into `[1., 6.]`. Back-to-back slots from 8 to 10 and 10 to 12 combine into `[8., 12.]`.

### 3. Why `interval_spans` returns 5 and 4

```python
import tidyspan

raw = tidyspan.process_csv_intervals("teachers_periods.csv", start_col="start", end_col="end")
merged = tidyspan.merge_intervals(raw)
spans = tidyspan.interval_spans(merged)
print(spans)
```

```text
[[ 1.  6.  5.]
 [ 8. 12.  4.]]
```

After merging, `6.0 - 1.0 = 5.0` and `12.0 - 8.0 = 4.0`. Checking `raw` shows each teacher's entry on its own, while computing spans on `merged` shows the actual covered duration without double-counting.

### 4. Empty or all-invalid schedule CSV

```python
import tidyspan

raw = tidyspan.process_csv_intervals("empty_schedule.csv", start_col="start", end_col="end")
print(raw)
```

```text
[]
```

When no valid rows remain, it returns an empty array instead of raising.

---

## Full test: everything at once

```python
import tidyspan

raw = tidyspan.process_csv_intervals("teachers_periods.csv", start_col="start", end_col="end")
merged = tidyspan.merge_intervals(raw)
spans = tidyspan.interval_spans(merged)

print("raw:\n", raw)
print("merged:\n", merged)
print("spans:\n", spans)
```

### Output

```text
raw:
 [[ 1.  4.]
 [ 3.  6.]
 [ 8. 10.]
 [10. 12.]]
merged:
 [[ 1.  6.]
 [ 8. 12.]]
spans:
 [[ 1.  6.  5.]
 [ 8. 12.  4.]]
```

### What happened here

- `raw` kept every teacher's row separate for inspection: `[1., 4.]`, `[3., 6.]`, `[8., 10.]`, and `[10., 12.]`.
- `merged` combined overlapping and touching periods so shared slots are not counted twice: `[1., 6.]` and `[8., 12.]`.
- `spans` calculated each merged duration: `5.` for the first block and `4.` for the second block.