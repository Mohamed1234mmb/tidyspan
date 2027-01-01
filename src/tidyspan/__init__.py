from .merge import (
    dec_ordered_pairs,
    dec_ordered_pairs_df,
    from_csv,
    interval_spans,
    merge_intervals,
    process_csv_intervals,
)
from .set.intersection import intersect_adjacent, intersection_intervals
from .set.union import union_intervals
from .set.jac import jac

__version__ = "0.2.0"

__all__ = [
    "__version__",
    "dec_ordered_pairs",
    "dec_ordered_pairs_df",
    "from_csv",
    "interval_spans",
    "merge_intervals",
    "process_csv_intervals",
    "union_intervals",
    "intersection_intervals",
    "intersect_adjacent",
    "jac",
]