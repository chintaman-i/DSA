def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0,n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1] = arr[j+1],arr[j]
                swapped = True
        if not swapped:
            break
    return arr
# arr = [3,4,1,2,7,4,0]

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

num = int(input('Enter number of elements:'))
arr=[]
for i in range(num):
    val = int(input(''))
    arr.append(val)
sorted = bubble_sort(arr)
print('Sorted')
print(sorted)
key = int(input('Enter key to find:'))
result = binary_search(sorted,key)

print(f"Element is present at position {result+1}" if result != -1 else "Element is not present in array")