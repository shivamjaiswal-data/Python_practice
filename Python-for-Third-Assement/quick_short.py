def quick_sort(arr):
    if len(arr) <1 :
        return arr 
    pi = arr[0]
    left = []
    right = []
    for i in range(1,len(arr)):
        if arr[i]> pi :
            right.append(arr[i])
        else :
            left.append(arr[i])

    return quick_sort(left) + [pi] + quick_sort(right)

print(quick_sort([5,4,3,5,7,24]))

