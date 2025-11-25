def bubble_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        for j in range(0, n - i - 1):

            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
def print_array(arr):
    for x in arr:
        print(x, end=" ")
    print()

arr = [5, 1, 4, 2, 8]
print("Original array:")
print_array(arr)

bubble_sort(arr)

print("Sorted array:")
print_array(arr)
