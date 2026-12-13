
import numpy as np

names = ["Rahul","Aman","Priya","Sneha","Karan","Riya","Arjun","Neha","Vikas","Anjali"]

marks = np.array([
    [78, 85, 90, 67, 88],
    [56, 72, 69, 80, 75],
    [91, 89, 95, 92, 87],
    [65, 70, 74, 68, 72],
    [82, 76, 81, 79, 85],
    [88, 92, 84, 90, 89],
    [45, 55, 60, 52, 49],
    [73, 81, 77, 85, 80],
    [69, 64, 71, 75, 68],
    [95, 93, 91, 96, 94]
])

print("Student marks")
print(marks)

total = np.sum(marks,axis=1)
avg = np.mean(marks,axis=1)

print("\nTotal marks of students")
print(total)

print("\nAverage marks")
print(avg)

for i in range(len(names)):
    print(names[i],"=",avg[i])

highest = np.max(marks)
lowest = np.min(marks)

print("\nHighest marks in class:",highest)
print("Lowest marks in class:",lowest)

sub_avg = np.mean(marks,axis=0)

print("\nSubject average")
print(sub_avg)

for i in range(len(sub_avg)):
    print("Subject",i+1,"average is",sub_avg[i])

topper = np.argmax(avg)

print("\nTopper is",names[topper])
print("Topper average:",avg[topper])

percentage = (total/500)*100

print("\nPercentage of students")

for i in range(len(names)):
    print(names[i],round(percentage[i],2),"%")

passed = percentage >= 60

print("\nStudents who passed")
print(np.array(names)[passed])

failed = percentage < 60

print("\nStudents who failed")
print(np.array(names)[failed])

print("\nMarks above 80")
print(marks[marks>80])

new_marks = marks + 5
new_marks = np.where(new_marks>100,100,new_marks)

print("\nMarks after adding 5 grace marks")
print(new_marks)

print("\nSorted average marks")
print(np.sort(avg))

print("\nStudent with lowest average")
low = np.argmin(avg)
print(names[low],avg[low])

print("\nMedian marks")
print(np.median(marks))

print("\nStandard deviation")
print(np.std(marks))

print("\nVariance")
print(np.var(marks))

print("\nTranspose of marks array")
print(marks.T)

print("\nReshaped array")
print(marks.reshape(5,10))

print("\nFirst five students")
print(marks[:5])

print("\nPython subject marks")
print(marks[:,0])

print("\nStudents scoring more than 85 in first subject")
print(np.array(names)[marks[:,0]>85])

print("\nNumber of students:",len(names))

print("\nTotal marks of whole class")
print(np.sum(marks))

print("\nMaximum marks in each subject")
print(np.max(marks,axis=0))

print("\nMinimum marks in each subject")
print(np.min(marks,axis=0))

print("\nRandom marks generated")
random_marks = np.random.randint(40,100,(5,5))
print(random_marks)

print("\nRandom array average")
print(np.mean(random_marks))

print("\nElement wise multiplication")
print(marks*2)

print("\nAdding two arrays")
a = np.array([10,20,30,40,50])
b = np.array([5,10,15,20,25])

print(a+b)
print(a-b)
print(a*b)
print(a/b)

print("\nChecking marks")
for i in range(len(names)):
    if avg[i]>=85:
        print(names[i],"got excellent marks")
    elif avg[i]>=70:
        print(names[i],"got good marks")
    elif avg[i]>=60:
        print(names[i],"passed")
    else:
        print(names[i],"needs improvement")

print("\nFinal result generated")