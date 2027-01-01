# Importing `tidyspan`

Pick whichever import style feels clearest for the file you are writing.

## Ways to write the import

### 1. Import the whole package
Use this when you want `tidyspan.` in front of every function so it is obvious where it came from.

```python
import tidyspan

merged = tidyspan.merge_intervals([(1, 4), (4, 6), (6, 9)])
```

### 2. Import specific functions
Use this when you want short names without repeating `tidyspan.`.

```python
from tidyspan import dec_ordered_pairs_df, merge_intervals, union_intervals

merged = merge_intervals([(1, 4), (4, 6), (6, 9)])
starts, ends = union_intervals([(1, 4), (4, 6), (6, 9)])
df = dec_ordered_pairs_df([(1, 4), (4, 6), (6, 9)])
```

### 3. Import from a submodule or use an alias
Use this when you want one function from a specific file inside `tidyspan`, or a shorter nickname to avoid name clashes.

```python
from tidyspan.merge import dec_ordered_pairs_df as df_from_merge
import tidyspan.merge as ts

df1 = df_from_merge([(1, 4), (4, 6)])
df2 = ts.dec_ordered_pairs_df([(1, 4), (4, 6)])
```

## What does not work

`dec_ordered_pairs_df` is a function inside `tidyspan.merge`, not a separate module, so importing it like a module fails:

```python
import tidyspan.merge.dec_ordered_pairs_df
df_empty = dec_ordered_pairs_df([(None, None), ("x", "y")])
```

## Complete example

```python
import tidyspan
from tidyspan import dec_ordered_pairs_df, merge_intervals, union_intervals
from tidyspan.merge import dec_ordered_pairs_df as df_from_merge
import tidyspan.merge as ts

data = [(1, 4), (4, 6), (6, 9)]

print("package prefix:", tidyspan.merge_intervals(data))
print("direct merge:", merge_intervals(data))
print("direct union:", union_intervals(data))
print("aliased merge fn:", df_from_merge(data))
print("aliased module:", ts.dec_ordered_pairs_df(data))
```