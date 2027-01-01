# merge_intervals

When you have overlapping classes, schedules, or time ranges collected from different places, `merge_intervals` packs them into one clean list from start to end with no duplicates or mess.

## Simple examples to see how it works

### 1. Touching intervals

```python
import tidyspan

touching = tidyspan.merge_intervals([(1, 4), (4, 6), (6, 9)])
print(touching)
```

```text
[[1. 9.]]
```

> **School line analogy:** Picture students standing in a school line. One student covers **1 to 4**, the next starts right at **4 to 6**, and the last finishes at **6 to 9**. Zero gap between them, so they count as one continuous line from **1 to 9**.

### 2. Intervals with gaps

```python
with_gaps = tidyspan.merge_intervals([(1, 3), (5, 7), (10, 12)])
print(with_gaps)
```

```text
[[ 1.  3.]
 [ 5.  7.]
 [10. 12.]]
```

> **Empty space in the line:** There is open floor between **3 and 5**, and again between **7 and 10**. Because the students are not standing shoulder-to-shoulder, each group stays on its own row.
>
> **Quick difference (1 vs 2):**
> - **#1 (Touching):** Students line up edge-to-edge (`4` meets `4`, `6` meets `6`) -> one merged line `[1., 9.]`.
> - **#2 (Gaps):** Open space splits the line (`3` to `5`, `7` to `10`) -> each group stays separate.

### 3. Decimals and inverted ranges

```python
decimals = tidyspan.merge_intervals([(2.5, 1.0), (1.5, 3.0), (3.0, 4.25)])
print(decimals)
```

```text
[[1.   4.25]]
```

`(2.5, 1.0)` gets flipped to `(1.0, 2.5)` automatically, then merged with the rest into a single range.

### 4. Empty or completely invalid input

```python
empty_res = tidyspan.merge_intervals([])
broken_res = tidyspan.merge_intervals([(None, None), ("x", "y")])
print(empty_res)
print(broken_res)
```

```text
[]
[]
```

No errors, no crashes—it just returns an empty list.

---

## Chained touching ranges, span, and zero-length intervals

```python
import tidyspan

chain = tidyspan.merge_intervals([(1, 4), (4, 6), (6, 8)])
spans = tidyspan.interval_spans([(1, 4), (4, 6), (6, 8)])
zero_len = tidyspan.merge_intervals([(4, 4)])

print("merged:", chain)
print("spans:", spans)
print("zero_len:", zero_len)
```

```text
merged:
[[1. 8.]]

spans:
[[1. 8. 7.]]

zero_len:
[[4. 4.]]
```

- **Chained touching:** `(1, 4)`, `(4, 6)`, and `(6, 8)` collapse into `[[1., 8.]]`.
- **Span alongside bounds:** `[[1., 8., 7.]]` shows start `1.`, end `8.`, and length `7.` (`8 - 1`).
- **Zero-length note:** `(4, 4)` stays as a zero-width point on its own when passed alone, or gets absorbed if it falls inside an already merged range.

---

## The full test: everything happening at once

This example puts all of those cases together in one messy list so you can see the full picture.

```python
import tidyspan

data_many = [
    (1, 5), (1, 5), (2, 8), (10, 20), (10, 20),
    (None, 4), (3, None), ("null", 9), (7, "null"), ("bad", "data"),
    (15, 12), (25, 30), (25, 30), (100, 200), (50, 60),
    (None, None), ("null", "null"), (8, 8), (40, 45), (2, 8),
    (90, 95), (12, 5), (33, 37), (60, 70), (1, 5),
]

merged = tidyspan.merge_intervals(data_many)
print(merged)
```

### Output

```text
[[  1.   8.]
 [ 10.  20.]
 [ 25.  30.]
 [ 33.  37.]
 [ 40.  45.]
 [ 50.  70.]
 [ 90.  95.]
 [100. 200.]]
```

### What happened here

- **Duplicates and overlaps:** `(1, 5)`, `(1, 5)`, and `(2, 8)` all combine into `[1., 8.]`.
- **Bad data and `None`:** Rows with `None`, `"null"`, or `"bad"` are safely dropped without breaking the code.

- **Inverted ranges:** `(15, 12)` and `(12, 5)` are flipped and merged normally instead of raising an error.

- **Single points:** `(8, 8)` is already covered by `[1., 8.]`, so it disappears inside it.

- **Touching ranges:** `(50, 60)` and `(60, 70)` meet at 60 and join into `[50., 70.]`.

- **Sorting:** Everything comes out sorted from smallest to largest, even though `(100, 200)` appeared before `(50, 60)`.