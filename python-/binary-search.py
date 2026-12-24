def binary_search(arr,target):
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
    return -1 

list = int(input("Enter how many number you want to enter :"))
arr = []
for i in range (list) :
   
    num = int(input(f"Enter your {i}th element :"))
    arr.append(num)
target = int(input("Enter your Target Number "))
print(binary_search(arr,target))


   
        
