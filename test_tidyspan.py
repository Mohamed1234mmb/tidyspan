import numpy as np
import pandas as pd
import tidyspan

def datetime_spans(intervals, unit="h", strict=True):
    df = pd.DataFrame(intervals, columns=["start", "end"])
    s = pd.to_datetime(df["start"], errors="coerce")
    e = pd.to_datetime(df["end"], errors="coerce")

    if strict:
        if s.isna().any() or e.isna().any():
            raise ValueError("Invalid or missing datetime values found.")
        if (s > e).any():
            raise ValueError("Reversed datetime interval detected.")

    s_sec = s.dt.as_unit("s").to_numpy(dtype="int64")
    e_sec = e.dt.as_unit("s").to_numpy(dtype="int64")
    num_intervals = np.column_stack([s_sec, e_sec])

    merged_spans = tidyspan.interval_spans(num_intervals)

    divisors = {"s": 1, "m": 60, "h": 3600, "d": 86400}
    if unit not in divisors:
        raise ValueError("Unit must be 's', 'm', 'h', or 'd'.")

    result = pd.DataFrame(merged_spans, columns=["start_sec", "end_sec", "duration"])
    result["start"] = pd.to_datetime(result["start_sec"], unit="s")
    result["end"] = pd.to_datetime(result["end_sec"], unit="s")
    result[f"duration_{unit}"] = result["duration"] / divisors[unit]

    return result[["start", "end", f"duration_{unit}"]]

logs = [
    ("2027-01-01 08:00:00", "2027-01-01 10:30:00"),
    ("2027-01-01 09:30:00", "2027-01-01 12:00:00"),
    ("2027-01-01 13:00:00", "2027-01-01 15:00:00")
]

print(datetime_spans(logs, unit="h"))
