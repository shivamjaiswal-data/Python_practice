import numpy as np

students=np.array([67,89,45,92,34,76,88,56,98,43,72,81])

print(students)

average=np.mean(students)

print("average is",average)

print(students[students>=75])

print(students[students<40])

passed=np.sum(students>=40)
failed=np.sum(students<40)

print(passed)
print(failed)

percentage=(students/100)*100

print(percentage)

rank=np.sort(students)[::-1]

print(rank)

print(np.argmax(students))
print(np.argmin(students))