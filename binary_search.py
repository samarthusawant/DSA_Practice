arr = [5,9,17,23,25,45,59,63,71,89]
key = 45
low = 0
high = len(arr) - 1

while low <= high:
    mid = (low + high) // 2

    if key == arr[mid]:
        print("Element found at index:",mid)
        break
    elif key > arr[mid]:
        low = mid + 1
    else:
        high = mid - 1

else:
    print("Elements not found")

