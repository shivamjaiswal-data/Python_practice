def quick_short(arr):
    if len(arr)<=1:
        return arr
    left = []
    right = []
    pi = arr[0]
    for i in range (1,len(arr)):
        if arr[i]> pi :
            right.append(arr[i])
        else:
            left.append(arr[i])
    return quick_short(left) + [pi] + quick_short(right) 


print(quick_short([12,13,1,4,45,15,16,]))