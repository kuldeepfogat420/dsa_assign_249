def binary_search(arr, x, low, high):
    if high >= low:
        mid = (low + high) // 2
        if arr[mid] == x:
            return mid
        if arr[mid] > x:
            return binary_search(arr, x, low, mid - 1)
        
        return binary_search(arr, x, mid + 1, high)
    return -1
arr = [2, 3, 4, 10, 40]
x = 10
result = binary_search(arr, x, 0, len(arr) - 1)
if result != -1:
    print(f"Element {x} found at index {result}")
else:
    print(f"Element {x} not found in array")
