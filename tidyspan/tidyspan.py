import os
import io
import numpy as np
import pandas as pd

MULTIPLE = 2


def check_to_intervals(values):
    arr = np.asarray(values, dtype=float)
    if arr.size == 0:
        return np.empty((0, MULTIPLE), dtype=float)

    if arr.ndim != 2 or arr.shape[1] != MULTIPLE:
        arr = arr.reshape(-1, MULTIPLE)

    mask = ~np.isnan(arr).any(axis=1) & (arr[:, 0] <= arr[:, 1])
    return arr[mask]


def merge_intervals(values):
    clean = check_to_intervals(values)
    if clean.size == 0:
        return np.empty((0, MULTIPLE), dtype=float)

    unique = np.unique(clean, axis=0)
    starts, ends = unique[:, 0], unique[:, 1]

    running_max = np.maximum.accumulate(ends)
    prev_max = np.r_[-np.inf, running_max[:-1]]
    new_group = starts > prev_max

    group_ids = np.cumsum(new_group) - 1
    _, group_ids = np.unique(group_ids, return_inverse=True)

    merged_starts = starts[new_group]
    merged_ends = np.zeros(len(merged_starts), dtype=float)
    np.maximum.at(merged_ends, group_ids, ends)

    return np.column_stack([merged_starts, merged_ends])


def interval_spans(values):
    merged = merge_intervals(values)
    if merged.size == 0:
        return np.empty((0, 3), dtype=float)

    spans = (merged[:, 1] - merged[:, 0])[:, None]
    return np.hstack([merged, spans])


def process_csv_intervals(
    file_path_csv, start_col=0, end_col=1, header="infer", show_columns=False
):
    if isinstance(file_path_csv, str) and os.path.exists(file_path_csv):
        df = pd.read_csv(file_path_csv, header=header)
    else:
        df = pd.read_csv(io.StringIO(file_path_csv), header=header)

    if show_columns:
        print(df.columns.tolist())

    start_vals = df.iloc[:, start_col] if isinstance(start_col, int) else df[start_col]
    end_vals = df.iloc[:, end_col] if isinstance(end_col, int) else df[end_col]

    return np.column_stack([
        pd.to_numeric(start_vals, errors="coerce").to_numpy(dtype=float),
        pd.to_numeric(end_vals, errors="coerce").to_numpy(dtype=float),
    ])


def from_csv(
    build, start_col=0, end_col=1, header="infer", show_columns=False
):
    raw_pairs = process_csv_intervals(
        build,
        start_col=start_col,
        end_col=end_col,
        header=header,
        show_columns=show_columns,
    )
    span_rows = interval_spans(raw_pairs)
    return pd.DataFrame(span_rows, columns=["start", "end", "span"])