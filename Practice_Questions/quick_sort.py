def quick_sort(arr,low,high):
    if low>=high:
        return
    pivot = arr[low]
    i  = low+1
    j = high
    while i<=j:
        while(i<=j and arr[i]<=pivot):
            i = i+1
        while(i<=j and arr[j]>pivot):
            j = j-1
        if i<=j:
            arr[i],arr[j] = arr[j],arr[i]
        else:
            break
    arr[low],arr[j] = arr[j],arr[low]
    quick_sort(arr,low,j-1)
    quick_sort(arr,j+1,high)

arr = []
num = int(input('Enter number of elements:'))
for i in range(num):
    val=int(input('Enter element: '))
    arr.append(val)
quick_sort(arr, 0, len(arr) - 1)
print('Sorted:',arr)