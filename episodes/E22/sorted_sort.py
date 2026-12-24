# sorted() makes a new list; list.sort() sorts in place.
tags = [49, 91, 58, 119, 103, 47, 172, 78]
new = sorted(tags)
print("sorted(tags) ", new)
print("tags         ", tags)
result = tags.sort()
print("tags.sort()  ", result)
print("tags         ", tags)
print("reverse=True ", sorted(tags, reverse=True))
print("any iterable ", sorted("delta"))
