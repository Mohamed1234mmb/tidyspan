import os
import io
import numpy as np
import pandas as pd
from .set.union import union_intervals
from collections.abc import Sequence
from typing import Literal

MULTIPLE = 2
CALL_OUT_THE_FIRST_COLUMN=0
CALL_OUT_THE_SECOND_COLUMN=1


def check_to_intervals(values):
    raw = np.asarray(values, dtype=object)
    if raw.size == 0:
        return np.empty((0, MULTIPLE), dtype=float)

    if raw.ndim != 2 or raw.shape[1] != MULTIPLE:
        raw = raw.reshape(-1, MULTIPLE)

    col0 = pd.to_numeric(raw[:, CALL_OUT_THE_FIRST_COLUMN], errors="coerce").astype(float)
    col1 = pd.to_numeric(raw[:, CALL_OUT_THE_SECOND_COLUMN], errors="coerce").astype(float)

    arr = np.column_stack([col0, col1])

    mask = ~np.isnan(arr).any(axis=1) 
    return arr[mask]

def dec_ordered_pairs (values) :
    ordered_p = check_to_intervals(values)
    sorted_p = np.sort(ordered_p, axis=1)
    unique_p = np.unique(sorted_p, axis=0)
    return unique_p[: , CALL_OUT_THE_FIRST_COLUMN] , unique_p[: , CALL_OUT_THE_SECOND_COLUMN]


def dec_ordered_pairs_df (values) :
    starts, ends = dec_ordered_pairs(values)
    return pd.DataFrame({"start": starts, "end": ends})

def merge_intervals(values):
    clean = check_to_intervals(values)
    if clean.size == 0:
        return np.empty((0, MULTIPLE), dtype=float)

    starts, ends = dec_ordered_pairs(clean)
    order = np.argsort(starts, kind="mergesort")
    starts = starts[order]
    ends = ends[order]

    out_starts, out_ends = union_intervals(np.column_stack((starts, ends)))
    return np.column_stack((out_starts, out_ends))


def interval_spans(values):
    merged = merge_intervals(values)
    if merged.size == 0:
        return np.empty((0, 3), dtype=float)

    spans = (merged[:, CALL_OUT_THE_SECOND_COLUMN] - merged[:, CALL_OUT_THE_FIRST_COLUMN])[:, None]
    return np.hstack([merged, spans])


def process_csv_intervals(
    file_path_csv,
    start_col=0,
    end_col=1,
    header: int | Sequence[int] | Literal["infer"] | None = "infer",
    show_columns=False,
):
    if isinstance(file_path_csv, str) and os.path.exists(file_path_csv):
        df = pd.read_csv(file_path_csv, header=header)
    else:
        df = pd.read_csv(io.StringIO(file_path_csv), header=header)

    if show_columns:
        print(df.columns.tolist())

    start_vals = df.iloc[:, start_col] if isinstance(start_col, int) else df[start_col]
    end_vals = df.iloc[:, end_col] if isinstance(end_col, int) else df[end_col]

    s = np.asarray(start_vals, dtype=object)
    e = np.asarray(end_vals, dtype=object)
    return check_to_intervals(np.column_stack([s, e]))


def from_csv(
    build, start_col=0, end_col=1, show_columns=False
):
    raw_pairs = process_csv_intervals(
        build,
        start_col=start_col,
        end_col=end_col,
        show_columns=show_columns,
    )
    span_rows = interval_spans(raw_pairs)
    return pd.DataFrame(span_rows, columns=["start", "end", "span"])