import tidyspan

shifts = [(9, 12), (11, 14), (16, 18)]

print("Merged:", tidyspan.merge_intervals(shifts))
print("Spans:", tidyspan.interval_spans(shifts))