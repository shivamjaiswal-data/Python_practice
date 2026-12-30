
def bubble_short(arr):
    for i in range(len(arr)-1):
        for j  in range (len(arr)-1-i):
            if arr[j] > arr[j+1]:
                arr[j],arr[j+1] = arr[j+1],arr[j]
    return arr



print(bubble_short([12,13,1,4,45,15,16,]))



        
