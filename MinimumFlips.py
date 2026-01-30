# Program to find the ranges of 1s to flip to make all elements 0

def find_flips(arr):
    n = len(arr)
    i = 0
    while i < n:
        if arr[i] == 1:
            start = i
            while i < n and arr[i] == 1:
                i += 1
            end = i - 1
            print(f"From {start} to {end}")
        else:
            i += 1

# Example usage
arr1 = [0, 1, 1, 0, 0, 0, 1, 1]
print("For arr =", arr1)
find_flips(arr1)

arr2 = [0, 0, 0, 0, 0, 0, 0, 0]
print("For arr =", arr2)
find_flips(arr2)
