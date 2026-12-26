def binary_search(arr,key):
    low = 0
    high = len(arr)-1
    while low<=high:
        mid = (low+high)//2
        if arr[mid] == key:
            return mid
        elif arr[mid]<key:
            low = mid+1
        else:
            high = mid-1
    return -1

# arr = [1,2,3,4,5,6,7]
num = int(input('Enter number of elements:'))
arr=[]
for i in range(num):
    val = int(input('Enter element in sorted order:'))
    arr.append(val)
key = 4
result =binary_search(arr,key)

print(f"Element is present at index {result}" if result != -1 else "Element is not present in array")