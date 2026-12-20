def min_max(numbers):
    lowest = min(numbers)
    highest = max(numbers)
    return lowest, highest
print(min_max([45, 12, 78, 3, 56]))
lowest, highest = min_max([45, 12, 78, 3, 56])
print(lowest, highest)