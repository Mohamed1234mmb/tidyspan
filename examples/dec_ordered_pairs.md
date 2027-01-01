# dec_ordered_pairs

In a school, class times from different teachers can have missing cells, flipped numbers, or random text. This function keeps only the valid ordered pairs and splits them into two arrays: start times and end times.

```python
from tidyspan import dec_ordered_pairs

data = [(1, 5), (2, 8), (None, 4), ("bad", "data"), (15, 12)]
starts, ends = dec_ordered_pairs(data)

print("starts:", starts)
print("ends:", ends)
```

## Output

```text
starts: [1. 2.]
ends: [5. 8.]
```

---

## Simple examples

### 1. Clean pairs

```python
from tidyspan import dec_ordered_pairs

starts, ends = dec_ordered_pairs([(8, 10), (10, 12), (13, 15)])
print("starts:", starts)
print("ends:", ends)
```

```text
starts: [ 8. 10. 13.]
ends: [10. 12. 15.]
```

All pairs are already valid and ordered, so every start goes to `starts` and every end goes to `ends`.

### 2. Flipped ranges are skipped

```python
from tidyspan import dec_ordered_pairs

starts, ends = dec_ordered_pairs([(1, 5), (10, 4), (6, 9)])
print("starts:", starts)
print("ends:", ends)
```

```text
starts: [1. 6.]
ends: [5. 9.]
```

`(10, 4)` is not an ordered pair where start is before end, so it gets dropped instead of raising an error.

### 3. Missing values and text rows

```python
from tidyspan import dec_ordered_pairs

starts, ends = dec_ordered_pairs([(2, 7), (None, 5), (3, None), ("x", "y")])
print("starts:", starts)
print("ends:", ends)
```

```text
starts: [2.]
ends: [7.]
```

Only `(2, 7)` survives; incomplete or non-numeric rows are filtered out.

### 4. Empty or all-invalid input

```python
from tidyspan import dec_ordered_pairs

starts, ends = dec_ordered_pairs([])
print("starts:", starts)
print("ends:", ends)
```

```text
starts: []
ends: []
```

When nothing valid is left, both arrays come back empty.

---

## Full test: everything at once

```python
from tidyspan import dec_ordered_pairs

messy_periods = [
    (1, 4), (4, 7), (None, 6), ("null", 9), (12, 8),
    (5, 5), (9, 11), ("bad", "data"), (None, None), (2.5, 6.5),
]

starts, ends = dec_ordered_pairs(messy_periods)
print("starts:", starts)
print("ends:", ends)
```

### Output

```text
starts: [1.  4.  5.  9.  2.5]
ends: [ 4.   7.   5.  11.   6.5]
```

### What happened here

- Valid pairs stay: `(1, 4)`, `(4, 7)`, `(5, 5)`, `(9, 11)`, and `(2.5, 6.5)` are split cleanly into `starts` and `ends`.

- Missing and text rows drop out: `(None, 6)`, `("null", 9)`, `("bad", "data")`, and `(None, None)` do not break the call.

- Flipped pairs get excluded: `(12, 8)` is left out because it is not in ascending order.