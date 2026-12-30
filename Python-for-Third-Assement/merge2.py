def merge_short(arr):
    if len(arr)<= 1 :
        return arr 

    mid = len(arr)//2 

    left_arr =  arr[:mid]
    right_arr = arr[mid:]

    left_arr = merge_short(left_arr)
    right_arr = merge_short(right_arr)

    return merge_array(left_arr,right_arr)

def merge_array(left,right):
    result = []
    i , j = 0 , 0 
    n , m  = len(left),len(right )

    while i < n and j < m :
        if left[i] <= right[j]:
            result.append(left[i])
            i = i+ 1
        else:
             result.append(right[j])
             j = j+ 1


    if i < n :
        while i > n :
             result.append(left[i])
             i = i + 1 

    if j < m :
        while j < m :
            result.append(right[j])
            j = j +1

    return result

def merge_short(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left_arr = arr[:mid]
    right_arr = arr[mid:]

    left_arr = merge_short(left_arr)
    right_arr = merge_short(right_arr)

    return merge_array(left_arr, right_arr)


def merge_array(left, right):
    result = []
    i, j = 0, 0
    n, m = len(left), len(right)

    while i < n and j < m:
        if left[i] <= right[j]:
            result.append(left[i])
            i = i + 1
        else:
            result.append(right[j])
            j = j + 1

    # Yahan '<' hona chahiye ('>' nahi)
    if i < n:
        while i < n:
            result.append(left[i])
            i = i + 1

    if j < m:
        while j < m:
            result.append(right[j])
            j = j + 1

    return result


# Soft-coded: User se dynamic input lena
user_input = input("Numbers enter karein (space dekar): ")
arr = list(map(int, user_input.split()))

print("Sorted list:", merge_short(arr))


