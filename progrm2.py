# Define a sorted array
arr = [10, 25, 30, 45, 50, 60]

# Input element to search
key = int(input("Enter the element to search: "))

# Binary search
low = 0
high = len(arr) - 1
found = False

while low <= high:
    mid = (low + high) // 2
    
    if arr[mid] == key:
        print("Element found at index:", mid)
        found = True
        break
    elif arr[mid] < key:
        low = mid + 1
    else:
        high = mid - 1

if not found:
    print("Element not found")