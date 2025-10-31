def k_largest_sort(nums, k):
    return sorted(nums, reverse=True)[:k]


numbers = [3, 1, 5, 12, 2, 11, 7]
k = 3
print("K largest elements:", k_largest_sort(numbers, k))
