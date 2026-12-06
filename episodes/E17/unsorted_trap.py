# The exam trap: binary search on a list that is NOT sorted.
import csv
from binary_search import binary_search

rows = list(csv.DictReader(open("../../data/packages.csv")))
file_order = [r["tracking"] for r in rows]       # not sorted
t = "DC83606849"
print("in the list?", t in file_order)
print("binary search, unsorted:", binary_search(file_order, t))
print("binary search, sorted:  ", binary_search(sorted(file_order), t))
