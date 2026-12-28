# tidyspan

## Why?

I made this library to save time. I got tired of writing long code just to join time ranges that overlap and find their start, end, and length, so I put it all in one easy tool to make things simpler for everyone and save you the trouble. I know it's only a small thing, and because I'm going through tough times, I want to make my family happy and achieve my dream for them.

## Before `tidyspan`
Most of my testing was on small CSVs, just playing around with interval ideas, and even there I kept rebuilding the same cleanup and merge loop in Pandas from scratch:

I was trying this on different practice files like:

- **School / study blocks:** Toy CSVs of overlapping study sessions or extra classes where you want the actual time spent instead of counting the shared part twice.

- **Hospitals / shift logs:** Small practice tables of overlapping check-in or monitoring windows where messy rows need to collapse into one range.

- **Products / promos:** Sample sheets of overlapping discount periods or batch windows where blanks and bad rows get in the way.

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

## After (`tidyspan`)

### Installation

```bash
pip install tidyspan
```

Or directly from GitHub:

```bash
pip install git+https://github.com/Mohamed1234mmb/tidyspan.git
```

For local development:

```bash
pip install -e .
```

### Quick usage

```python
import pandas as pd
import tidyspan

# From a CSV file
spans_df = tidyspan.from_csv("study_blocks.csv", start_col="start", end_col="end")

# From Python tuples/lists
merged = tidyspan.merge_intervals([(1, 4), (3, 6), (8, 10)])
spans = tidyspan.interval_spans([(1, 4), (3, 6), (8, 10)])

# From a DataFrame
promos = pd.DataFrame({
    "promo_start": [1, 3, 10, None],
    "promo_end": [5, 7, 8, 12],
})

clean_promos = tidyspan.interval_spans(promos.dropna().to_numpy())
```

### API

- `merge_intervals(intervals)`: Sorts and merges overlapping intervals.
- `interval_spans(intervals)`: Returns the length of each interval after merging.
- `from_csv(path, start_col, end_col)`: Loads a CSV and returns a DataFrame with `start`, `end`, and `span`.

### Edge cases

- Empty interval lists.
- Rows with `None` or `NaN`.
- Inverted intervals where `start > end`.
- Non-overlapping intervals.

### License

MIT

## Support

If `tidyspan` saves you time or takes a bit of weight off your day, sponsoring it on [GitHub Sponsors](https://github.com/sponsors/Mohamed1234mmb) genuinely helps me through my current situation and brings me one step closer to making my family happy.