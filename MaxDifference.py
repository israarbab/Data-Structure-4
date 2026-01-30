# Program to find the maximum difference between two numbers in an array in O(n) time

def max_difference(arr):
    if not arr:
        return 0
    min_val = min(arr)
    max_val = max(arr)
    return max_val - min_val

# Example usage
a = [4, 5, 234, 2, 6, 82, 234, 5234]
print("Array:", a)
print("Maximum difference:", max_difference(a))
