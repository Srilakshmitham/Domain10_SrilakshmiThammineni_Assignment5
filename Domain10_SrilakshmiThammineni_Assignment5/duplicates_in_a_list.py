from collections import Counter

def find_duplicates(nums):
    count = Counter(nums)
    
    duplicates = [num for num, freq in count.items() if freq > 1]
    
    return duplicates

numbers = [1, 2, 3, 2, 4, 5, 1, 6, 2]
print("Duplicates:", find_duplicates(numbers))
