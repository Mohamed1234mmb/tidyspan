# jac (Jaccard similarity coefficient)

Jaccard index — the similarity ratio between two sets of intervals, measuring how much they overlap relative to their combined span.

Two people went to the supermarket on the same day, each staying during different windows depending on what they wanted to grab:
- Person A was inside from 1 to 5.
- Person B was inside from 3 to 8.

`jac` measures how much of their time overlapped relative to the total span both of them spent inside the supermarket:
- Shared time: 3 to 5 (2 hours).
- Total span from earliest entry to latest exit: 1 to 8 (7 hours).
- Ratio: `2 / 7` ≈ `0.2857`.

```python
import tidyspan

person_a = [(1, 5)]
person_b = [(3, 8)]

score = tidyspan.jac(person_a, person_b, decimals=3)

print("jac:", score)
```

## Output

```text
jac: 0.286
```

---

## Simple examples

### 1. Full precision without rounding

```python
import tidyspan

person_a = [(1, 5)]
person_b = [(3, 8)]

score = tidyspan.jac(person_a, person_b)

print("jac:", score)
```

```text
jac: 0.2857142857142857
```

Without `decimals`, the score keeps its full floating-point precision.

### 2. Two digits for a quick summary

```python
import tidyspan

person_a = [(1, 5)]
person_b = [(3, 8)]

score = tidyspan.jac(person_a, person_b, decimals=2)

print("jac:", score)
```

```text
jac: 0.29
```

Rounds the overlap ratio to two decimal places.

### 3. Both stayed the exact same hours

```python
import tidyspan

person_a = [(9, 12)]
person_b = [(9, 12)]

score = tidyspan.jac(person_a, person_b)

print("jac:", score)
```

```text
jac: 1.0
```

When both visits cover the exact same window, the overlap equals the union and returns `1.0`.

### 4. Never met or one did not go

```python
import tidyspan

person_a = [(8, 11)]
person_b = [(17, 20)]

print(tidyspan.jac(person_a, person_b))
print(tidyspan.jac([], [(1, 4)]))
```

```text
0.0
0.0
```

If they never overlapped or one person did not visit at all, it returns `0.0`.

---

## Full test: everything at once

```python
import tidyspan

person_a = [(1, 3), (6, 8)]
person_b = [(2, 4), (6, 9)]

exact = tidyspan.jac(person_a, person_b)

rounded = tidyspan.jac(person_a, person_b, decimals=3)

print("exact:", exact)
print("rounded:", rounded)

```

### Output

```text
exact: 0.5
rounded: 0.5
```

### What happened here

- Both visit lists were passed together as one pair `(person_a, person_b)`.

- `jac` merged each person's intervals and divided total overlap length by total union length.

- `exact` returned the full ratio, and `rounded` trimmed it to three decimal places.
```