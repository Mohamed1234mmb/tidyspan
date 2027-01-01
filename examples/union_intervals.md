# union_intervals

If study groups and review classes overlap in the school schedule, `union_intervals` joins the overlapping and touching ranges first, then hands you two clean arrays: `union_starts` and `union_ends`.

## Simple examples to see how it works

### 1. Touching school lines

```python
from tidyspan import union

u_starts, u_ends = union.union_intervals([(1, 4), (4, 6), (6, 9)])
print("union_starts:", u_starts)
print("union_ends:", u_ends)
```

```text
union_starts: [1.]
union_ends: [9.]
```

> **Shoulder-to-shoulder:** Students from `1 to 4`, `4 to 6`, and `6 to 9` stand with zero gap, so they collapse into one line starting at `1.` and ending at `9.`.

### 2. Lines with gaps

```python
from tidyspan import union

u_starts, u_ends = union.union_intervals([(1, 3), (5, 7), (10, 12)])
print("union_starts:", u_starts)
print("union_ends:", u_ends)
```

```text
union_starts: [ 1.  5. 10.]
union_ends: [ 3.  7. 12.]
```

> **Open floor between groups:** Gaps at `3 to 5` and `7 to 10` stay open, so each group keeps its own start and end.

### 3. Inverted pairs and decimals

```python
from tidyspan import union

u_starts, u_ends = union.union_intervals([(2.5, 1.0), (1.5, 3.0), (3.0, 4.25)])
print("union_starts:", u_starts)
print("union_ends:", u_ends)
```

```text
union_starts: [1.]
union_ends: [4.25]
```

Flipped `(2.5, 1.0)` is normalized to `(1.0, 2.5)` and fused with the rest into one start (`1.`) and one end (`4.25`).

### 4. Empty or invalid input

```python
from tidyspan import union

u_starts, u_ends = union.union_intervals([(None, None), ("x", "y")])
print("union_starts:", u_starts)
print("union_ends:", u_ends)
```

```text
union_starts: []
union_ends: []
```

Invalid rows are dropped cleanly without crashing, returning two empty arrays.

---

## The full test: everything happening at once

This example puts all of those cases together in one messy list so you can see the full picture.

```python
from tidyspan import union

data_many = [
    (1, 5), (1, 5), (2, 8), (10, 20), (10, 20),
    (None, 4), (3, None), ("null", 9), (7, "null"), ("bad", "data"),
    (15, 12), (25, 30), (25, 30), (100, 200), (50, 60),
    (None, None), ("null", "null"), (8, 8), (40, 45), (2, 8),
    (90, 95), (12, 5), (33, 37), (60, 70), (1, 5),
]

u_starts, u_ends = union.union_intervals(data_many)
print("union_starts:", u_starts)
print("union_ends:", u_ends)
```

### Output

```text
union_starts: [  1.  10.  25.  33.  40.  50.  90. 100.]
union_ends: [  8.  20.  30.  37.  45.  70.  95. 200.]
```

> **School line analogy:** Same messy roll call as `merge_intervals`, except now the final merged lines are split into two columns at the board: one sheet for every line's start (`union_starts`) and one sheet for every line's end (`union_ends`).

### What happened here

- **Overlaps and duplicates:** `(1, 5)`, `(1, 5)`, `(2, 8)`, `(12, 5)`, `(15, 12)`, and `(8, 8)` all collapse into start `1.` and end `8.`.

- **Touching blocks:** `(50, 60)` and `(60, 70)` meet at `60`, becoming start `50.` and end `70.`.

- **Dropped junk:** Rows with `None`, `"null"`, or `"bad"` never enter the final arrays.

- **Pair alignment:** Index `i` in `union_starts` always pairs with index `i` in `union_ends` (for example, `10.` and `20.`, then `90.` and `95.`).

- **Difference from `merge_intervals`:** `merge_intervals` gives you one 2D array of `[start, end]` rows, while `union_intervals` unpacks those exact same merged rows into separate `starts` and `ends` arrays.