# tidyspan

![tidyspan light](https://raw.githubusercontent.com/Mohamed1234mmb/tidyspan/main/assets/logo-light.png)

Merge overlapping or touching numeric intervals and compute `start`, `end`, and `span` without rewriting Pandas loops.

## Why?

I made this library to save time. I got tired of writing long code just to join time ranges that overlap and find their start, end, and length, so I put it all in one easy tool to make things simpler for everyone and save you the trouble. I know it's only a small thing, and because I'm going through tough times, I want to make my family happy and achieve my dream for them.

Full story: [STORY.md](https://github.com/Mohamed1234mmb/tidyspan/blob/main/STORY.md)

## Before `tidyspan`

```python
import pandas as pd

df = pd.read_csv("study_blocks.csv").dropna(subset=["start", "end"])
df = df[df["start"] <= df["end"]].sort_values("start")

merged = []
for start, end in zip(df["start"], df["end"]):
    if not merged or start > merged[-1][1]:
        merged.append([start, end])
    else:
        merged[-1][1] = max(merged[-1][1], end)

out = pd.DataFrame(merged, columns=["start", "end"])
out["span"] = out["end"] - out["start"]
```

## After `tidyspan`

### Installation

```bash
# From PyPI
pip install tidyspan

# Directly from GitHub
pip install git+https://github.com/Mohamed1234mmb/tidyspan.git

# Local editable install (after cloning)
pip install -e .
```

### Quick usage

```python
import pandas as pd
import tidyspan

# 1. CSV file (study blocks)
study_spans = tidyspan.from_csv("study_blocks.csv", start_col="start", end_col="end")

# 2. Merge overlapping or touching ranges
shifts = [(1, 4), (3, 6), (8, 10)]
merged_shifts = tidyspan.merge_intervals(shifts)

adjacent_shifts = [(1, 4), (4, 6)]
merged_adjacent = tidyspan.merge_intervals(adjacent_shifts)

# 3. Compute start, end, and span length
shift_spans = tidyspan.interval_spans(shifts)

# 4. DataFrame after dropping missing rows
promos = pd.DataFrame({
    "promo_start": [1, 3, 10, None],
    "promo_end": [5, 7, 8, 12],
})
clean_promos = tidyspan.interval_spans(promos.dropna().to_numpy())
```

### Set operations & validation

```python
import numpy as np
import pandas as pd
from tidyspan.set.intersection import intersect_adjacent, intersection_intervals
from tidyspan.set.jac import jac
from tidyspan.set.union import union_intervals

frame = pd.read_csv("NYC.csv", usecols=["pickup_datetime", "dropoff_datetime"])

starts = pd.to_datetime(frame["pickup_datetime"]).dt.as_unit("ns").to_numpy(dtype="int64")

ends = pd.to_datetime(frame["dropoff_datetime"]).dt.as_unit("ns").to_numpy(dtype="int64")

pairs = list(zip(starts, ends))

int_starts, int_ends = intersection_intervals(pairs)

adjacent = intersect_adjacent(starts, ends)

midpoint = len(pairs) // 2

similarity = jac(pairs[:midpoint], pairs[midpoint:], decimals=6)
```

## Examples

- [Import styles and usage guide](https://github.com/Mohamed1234mmb/tidyspan/blob/main/examples/import/demo.md)

- [Decimal ordered pairs](https://github.com/Mohamed1234mmb/tidyspan/blob/main/examples/dec_ordered_pairs.md)

- [Decimal pairs with DataFrames](https://github.com/Mohamed1234mmb/tidyspan/blob/main/examples/dec_ordered_pairs_df.md)

- [Merge and touching intervals](https://github.com/Mohamed1234mmb/tidyspan/blob/main/examples/merge_intervals.md)

- [Dirty data, nulls, and inverted ranges](https://github.com/Mohamed1234mmb/tidyspan/blob/main/examples/dirty_data.md)

- [CSV loading with `from_csv`](https://github.com/Mohamed1234mmb/tidyspan/blob/main/examples/from_csv.md)

- [CSV processing with `process_csv_intervals`](https://github.com/Mohamed1234mmb/tidyspan/blob/main/examples/process_csv_intervals.md)

- [Union intervals](https://github.com/Mohamed1234mmb/tidyspan/blob/main/examples/union_intervals.md)

- [Intersection and adjacent checks](https://github.com/Mohamed1234mmb/tidyspan/blob/main/examples/intersection.md)

- [Jaccard similarity (`jac`)](https://github.com/Mohamed1234mmb/tidyspan/blob/main/examples/jac.md)

## API

- `merge_intervals(intervals)`: Sorts, normalizes, and merges overlapping or touching intervals.

- `interval_spans(intervals)`: Returns `[start, end, span]` rows for merged intervals.

- `from_csv(path, start_col, end_col)`: Loads a CSV and returns a DataFrame with `start`, `end`, and `span` (pass `str(path)` when using `pathlib.Path`).

- `union_intervals(intervals)`: Computes merged union bounds.

- `intersection_intervals(intervals)`: Computes intersection bounds `(starts, ends)`.

- `intersect_adjacent(starts, ends)`: Evaluates adjacent intervals and returns a DataFrame with `start`, `end`, and `valid`.

- `jac(person_a, person_b, decimals=3)` takes two separate interval lists as positional arguments, not a single `(group_a, group_b)` tuple — for example: `jac([(1, 5)], [(3, 8)], decimals=3)` returns `0.286`.

## Edge cases

- Empty lists return `[]`.
- `None`, `np.nan`, and `pd.NA` entries are dropped before merging.

- Inverted intervals (such as `(8, 3)`) are normalized/merged instead of raising an error.
- Duplicate and zero-length intervals (such as `(4, 4)`) collapse cleanly.

- Touching intervals (such as `(1, 4)` and `(4, 6)`) merge into `[[1., 6.]]` by default.

- `from_csv` expects a `str` path rather than `pathlib.Path` in its current implementation.

`jac(person_a, person_b, decimals=3)` takes two separate interval lists as positional arguments, not a single `(group_a, group_b)` tuple

- `intersect_adjacent` may return fewer rows than `n - 1` after internal filtering.

## License

MIT

[STORY.md]: https://github.com/Mohamed1234mmb/tidyspan/blob/main/STORY.md

[CONTRIBUTING.md]: https://github.com/Mohamed1234mmb/tidyspan/blob/main/CONTRIBUTING.md

[LICENSE]: https://github.com/Mohamed1234mmb/tidyspan/blob/main/LICENSE

[examples]: https://github.com/Mohamed1234mmb/tidyspan/tree/main/examples

[nyc_numeric.csv]: https://github.com/Mohamed1234mmb/tidyspan/blob/main/nyc_numeric.csv

[study_blocks.csv]: https://github.com/Mohamed1234mmb/tidyspan/blob/main/study_blocks.csv

[test_tidyspan.py]: https://github.com/Mohamed1234mmb/tidyspan/blob/main/test_tidyspan.py
