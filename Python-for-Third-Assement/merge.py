
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
        
    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]
    
    left_half = merge_sort(left_half)
    right_half = merge_sort(right_half)
    
    return merge_array(left_half, right_half)

def merge_array(left, right):
    result = []
    i, j = 0, 0
    n, m = len(left), len(right)
    
    # Dono lists ke elements compare karke chhota element result mein dalein
    while i < n and j < m:
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
            
    # Agar left list mein kuch elements bach gaye hain
    if i < n:
        while i < n:
            result.append(left[i])
            i += 1
            
    # Agar right list mein kuch elements bach gaye hain
    if j < m:
        while j < m:
            result.append(right[j])
            j += 1
            
    return result




# Test karne ke liye:
print(merge_sort([18, 19, 2, 4, 45, 15, 16]))
