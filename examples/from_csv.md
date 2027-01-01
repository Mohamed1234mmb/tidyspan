# from_csv

In a hospital, shift logs from different wards can have missing cells, flipped times, or stray notes. This function reads the CSV, cleans the rows, merges overlapping or touching shifts, and returns a DataFrame with `start`, `end`, and `span`.

```python
import tidyspan

df = tidyspan.from_csv("hospital_shifts.csv", start_col="start", end_col="end")
print(df)
```

## Output

```text
   start   end  span
0    1.0   6.0   5.0
1    8.0  12.0   4.0
```

---

## Simple examples

### 1. Clean ward file

```python
import tidyspan

df = tidyspan.from_csv("ward_hours.csv", start_col="start", end_col="end")
print(df)
```

```text
   start   end  span
0    8.0  10.0   2.0
1   10.0  12.0   2.0
2   13.0  15.0   2.0
```

Every row is already valid, so `from_csv` loads the file and calculates `span` (`end - start`) for each shift.

### 2. Overlapping and touching nursing shifts

```python
import tidyspan

df = tidyspan.from_csv("nursing_shifts.csv", start_col="start", end_col="end")
print(df)
```

```text
   start   end  span
0    1.0   6.0   5.0
1    8.0  12.0   4.0
```

Overlapping and touching shifts merge into one clean block instead of repeating in the report.

### 3. Custom column names in clinic exports

```python
import tidyspan

df = tidyspan.from_csv(
    "er_roster.csv",
    start_col="shift_start",
    end_col="shift_end",
)
print(df)
```

```text
   start   end  span
0    2.0   7.0   5.0
```

You can read a ward export directly without renaming its headers first.

### 4. Empty or all-invalid CSV

```python
import tidyspan

df = tidyspan.from_csv("empty_ward.csv", start_col="start", end_col="end")
print(df)
```

```text
Empty DataFrame
Columns: [start, end, span]
Index: []
```

When no valid rows remain, it still returns an empty DataFrame with the expected columns.

---

## Full test: everything at once

```python
import tidyspan

df = tidyspan.from_csv("hospital_shifts.csv", start_col="start", end_col="end")
print(df)
```

### Output

```text
   start   end  span
0    1.0   6.0   5.0
1    8.0  12.0   4.0
```

### What happened here

- Rows were read and cleaned: missing cells or stray notes did not crash the import.
- Touching and overlapping shifts merged: `(1, 4)` with `(3, 6)` became `(1.0, 6.0)`, and `(8, 10)` with `(10, 12)` became `(8.0, 12.0)`.
- `span` was calculated automatically: `6.0 - 1.0 = 5.0` and `12.0 - 8.0 = 4.0`.

---

# process_csv_intervals

In a hospital, you sometimes need to inspect or combine raw CSV exports from multiple wards before merging anything. This function reads the interval columns from a CSV and returns a raw NumPy array without merging.

```python
import tidyspan

raw = tidyspan.process_csv_intervals("hospital_shifts.csv", start_col="start", end_col="end")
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

### 1. Read raw array from one ward file

```python
import tidyspan

raw = tidyspan.process_csv_intervals("ward_hours.csv", start_col="start", end_col="end")
print(raw)
```

```text
[[ 8. 10.]
 [10. 12.]
 [13. 15.]]
```

Rows come back as a NumPy array directly instead of a DataFrame.

### 2. Merge the raw array yourself

```python
import tidyspan

raw = tidyspan.process_csv_intervals("hospital_shifts.csv", start_col="start", end_col="end")
merged = tidyspan.merge_intervals(raw)
print(merged)
```

```text
[[ 1.  6.]
 [ 8. 12.]]
```

Keeping the raw array lets you control when merging happens.

### 3. Compute spans after reading

```python
import tidyspan

raw = tidyspan.process_csv_intervals("hospital_shifts.csv", start_col="start", end_col="end")
spans = tidyspan.interval_spans(raw)
print(spans)
```

```text
[[ 1.  6.  5.]
 [ 8. 12.  4.]]
```

You can reuse `raw` for checks, filtering, or passing into `interval_spans`.

### 4. Empty or all-invalid CSV

```python
import tidyspan

raw = tidyspan.process_csv_intervals("empty_ward.csv", start_col="start", end_col="end")
print(raw)
```

```text
[]
```

When no valid rows remain, it returns an empty array.

---

## Full test: everything at once

```python
import tidyspan

raw = tidyspan.process_csv_intervals("hospital_shifts.csv", start_col="start", end_col="end")
merged = tidyspan.merge_intervals(raw)
spans = tidyspan.interval_spans(raw)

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

- `raw` kept every ward row untouched for auditing before merging.
- `merged` combined overlapping and touching shifts into `[1., 6.]` and `[8., 12.]`.
- `spans` added the duration column: `5.` and `4.`.