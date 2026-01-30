# Program to find the length of the longest subarray with alternating odd-even numbers

def longest_alternating_subarray(arr):
    if not arr:
        return 0
    n = len(arr)
    max_len = 1
    current_len = 1
    for i in range(1, n):
        if (arr[i] % 2) != (arr[i-1] % 2):
            current_len += 1
            max_len = max(max_len, current_len)
        else:
            current_len = 1
    return max_len

# Example usage
a = [6, 4, 9, 4, 7, 2, 3, 4, 2, 52]
print("Array:", a)
print("Length of longest alternating subarray:", longest_alternating_subarray(a))
