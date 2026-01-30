# Program to find the missing number in an array of 1 to n

def find_missing_number(arr):
    n = len(arr) + 1
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(arr)
    return expected_sum - actual_sum

# Example usage
arr = [1, 4, 3, 2, 6]
print("Array:", arr)
print("Missing number:", find_missing_number(arr))
