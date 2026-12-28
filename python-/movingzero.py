arr = list(map(int, input("Enter array elements: ").split()))
temp = []
for i in arr:
    if i != 0:
        temp.append(i)

zero = arr.count(0)

for i in range(zero):
    temp.append(0)
print("Array after moving zeros:", temp)

