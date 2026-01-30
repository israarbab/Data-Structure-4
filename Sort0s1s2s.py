# Program to sort an array of 0s, 1s, and 2s in O(n) time using Dutch National Flag algorithm

def sort_012(arr):
    n = len(arr)
    low = 0
    mid = 0
    high = n - 1
    while mid <= high:
        if arr[mid] == 0:
            arr[low], arr[mid] = arr[mid], arr[low]
            low += 1
            mid += 1
        elif arr[mid] == 1:
            mid += 1
        else:
            arr[mid], arr[high] = arr[high], arr[mid]
            high -= 1

def print_array(arr):
    for num in arr:
        print(num, end=" ")
    print()

# Example usage
a = [0, 1, 1, 0, 1, 2, 1, 2, 0, 0, 0, 1]
print("Original array:")
print_array(a)
sort_012(a)
print("Sorted array:")
print_array(a)
