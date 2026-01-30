# Program to reverse an array

def reverse_array(arr):
    start = 0
    end = len(arr) - 1
    while start < end:
        arr[start], arr[end] = arr[end], arr[start]
        start += 1
        end -= 1

def print_array(arr):
    for num in arr:
        print(num, end=" ")
    print()

# Example usage
arr = [1, 2, 3, 4, 5]
print("Original array:")
print_array(arr)
reverse_array(arr)
print("Reversed array:")
print_array(arr)
