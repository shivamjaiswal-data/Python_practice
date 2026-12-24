def bubble_sort(arr):
    # low  =  0 
    # high = len(arr) -1 
    for i in range (len(arr)-1):
        for j in range (len(arr)-i-1):
            if arr[j]> arr[j+1]:
                arr[j] ,arr[j+1] = arr[j+1],arr[j]

    return arr

def binary_search(ar,target):
    ar = bubble_sort(arr)
    print("sorted arr:" , arr)
    low = 0 
    high = len (arr) -1


    while low <= high:
        mid = (low + high )//2
        if arr[mid] == target :
          return  "Traget is found at index :" , mid
        elif arr[mid] > target :
            high = mid - 1
        elif arr[mid ] < target :
            low =  mid + 1 
    return 'Not Found' 


list = int(input("Enter how many number you want to enter :"))
arr = []
for i in range (list) :
   
    num = int(input(f"Enter your {i}th element :"))
    arr.append(num)
target = int(input("Enter your Target Number "))


print(binary_search(arr,target))



   
        
