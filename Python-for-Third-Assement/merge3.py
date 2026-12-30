def megar_short(arr):
    if len(arr)<=1:
        return arr 
    mid = len(arr)//2
    left_arr= arr[:mid]
    right_arr = arr[mid:]

    left_arr= megar_short(left_arr)
    right_arr = megar_short(right_arr)

    return merge_short(left_arr,right_arr)


def merge_short(left,right):
    result = []
    i,j = 0 , 0 
    l , m = len(left),len(right)

    while i < l and j < m:
        if left[i] < right[j]:
            result.append(left[i])
            i = i +1 

        else:
            result.append(right[j])
            j = j + 1 

    if i < l:
        while i < l :
            result.append[left[i]]
            i =  i + 1 

    if j < m :
        while j< m :
            result.append(right[j])
            j = j + 1 
    return result 
print(megar_short([2, 4, 15, 16, 18, 19, 45]))

