# Intersection Functions in a Supermarket System

Gate counters at a supermarket record time windows on a number line:

- Gate 1: `1` to `5`
- Gate 2: `3` to `8`
- Gate 3: `10` to `12`

---

## 1. `intersection_intervals(values)` — Separate Example

```python
from tidyspan.set import intersection_intervals

gates = [(1, 5), (3, 8), (10, 12)]
overlap_starts, overlap_ends = intersection_intervals(gates)

print("starts:", overlap_starts)
print("ends:", overlap_ends)
```

```text
starts: [3.]
ends: [5.]
```

- Scans the full group of gate windows and returns only the collided segments as two NumPy arrays (`starts`, `ends`).

- Gate 1 `(1, 5)` and Gate 2 `(3, 8)` collide from `3` to `5`, so `[3.]` and `[5.]` are the only overlap bounds returned.

- Gate 3 `(10, 12)` has no overlap with the earlier windows, so it is dropped from the result.
- If fewer than two intervals are passed, it returns two empty float arrays.

---

## 2. `intersect_adjacent(starts, ends)` — Separate Example

```python
from tidyspan.set import intersect_adjacent

starts = [1, 3, 10]
ends = [5, 8, 12]

report = intersect_adjacent(starts, ends)
print(report)
```

```text
   start  end  valid
0    3.0  5.0   True
1   10.0  8.0  False
```

- Compares each consecutive pair of gates along the queue (`Gate 1 vs Gate 2`, `Gate 2 vs Gate 3`) and returns a `pandas.DataFrame` with `start`, `end`, and `valid`.

- Row `0` compares `(1, 5)` with `(3, 8)`: overlap runs from `3.0` to `5.0`, so `valid` is `True`.

- Row `1` compares `(3, 8)` with `(10, 12)`: there is no overlap (`10.0 > 8.0`), so `valid` is `False` while keeping `10.0` and `8.0` in the table to show the gap.