# dec_ordered_pairs_df

When you combine extra class sheets from many rooms, duplicates and messy rows show up. `dec_ordered_pairs_df` cleans those rows, removes duplicates, sorts them, and puts the surviving start and end times into a simple DataFrame.

## Simple examples to see how it works

### 1. Touching school desks

```python
from tidyspan import dec_ordered_pairs_df

df_touching = dec_ordered_pairs_df([(1, 4), (4, 6), (6, 9)])
print(df_touching)
```

```text
   start  end
0    1.0  4.0
1    4.0  6.0
2    6.0  9.0
```

> **Classroom desks analogy:** Even if desks `(1, 4)`, `(4, 6)`, and `(6, 9)` are pushed right next to each other in the room, each desk keeps its own slot on the sheet—no fusing them into one big desk.

### 2. Desks with gaps

```python
from tidyspan import dec_ordered_pairs_df

df_gaps = dec_ordered_pairs_df([(1, 3), (5, 7), (10, 12)])
print(df_gaps)
```

```text
   start   end
0    1.0   3.0
1    5.0   7.0
2   10.0  12.0
```

> **Empty aisle between desks:** The gaps at `3 to 5` and `7 to 10` stay untouched, and every valid desk gets its own row.

### 3. Inverted pairs and decimals

```python
from tidyspan import dec_ordered_pairs_df

df_decimals = dec_ordered_pairs_df([(2.5, 1.0), (1.5, 3.0), (3.0, 4.25)])
print(df_decimals)
```

```text
   start   end
0    1.5  3.00
1    3.0  4.25
```

> **Messy classroom desks:** Picture desks sitting in the room out of order, so we arrange them cleanly from start to end. `(2.5, 1.0)` is backwards (`start > end`), so it gets pulled out instead of staying as a valid desk, while `(1.5, 3.0)` and `(3.0, 4.25)` pass the check and appear in order as rows `1.5–3.0` and `3.0–4.25`.

### 4. Empty or invalid input

```python
from tidyspan import dec_ordered_pairs_df

df_empty = dec_ordered_pairs_df([(None, None), ("x", "y")])
print(df_empty)
```

```text
Empty DataFrame
Columns: [start, end]
Index: []
```

Broken slips (`None`, `"x"`, `"y"`) get tossed out cleanly, leaving an empty `start` / `end` table with zero crashes.

---

## The full test: everything happening at once

This example puts all of those cases together in one messy list so you can see the full picture.

```python
from tidyspan import dec_ordered_pairs_df

data_many = [
    (1, 5), (1, 5), (2, 8), (10, 20), (10, 20),
    (None, 4), (3, None), ("null", 9), (7, "null"), ("bad", "data"),
    (15, 12), (25, 30), (25, 30), (100, 200), (50, 60),
    (None, None), ("null", "null"), (8, 8), (40, 45), (2, 8),
    (90, 95), (12, 5), (33, 37), (60, 70), (1, 5),
]

df2 = dec_ordered_pairs_df(data_many)
print(df2)
```

### Output

```text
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
```

### What happened here

- **Duplicates removed:** Repeated desk entries like `(1, 5)`, `(2, 8)`, and `(25, 30)` show up only once.

- **Desks stay separate:** `(1, 5)` and `(2, 8)` stay on separate rows, and `(50, 60)` stays 
separate from `(60, 70)` even where they touch.

- **Single-point desks kept:** `(8, 8)` stays in the table as its own row (`8.0`, `8.0`).

- **Junk and backwards desks dropped:** `None`, `"null"`, `"bad"`, `(15, 12)`, and `(12, 5)` are all removed.

- **Sorted sheet:** Rows are ordered from `start` `1.0` down to `100.0`.