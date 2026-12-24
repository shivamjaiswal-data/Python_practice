arr = list(map(int, input("Enter array elements: ").split()))

n = int(input("Enter number to find: "))

found = False

for i in range(len(arr)):

    if arr[i] == n:
        print("Number found at index:", i)
        found = True
        break

if found == False:
    print("Number not found")