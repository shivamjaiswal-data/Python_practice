import numpy as np

x = np.random.randint(1,100,20)
y=np.random.randint(10,90,20)

print(x)
print(y)

z=x+y
print(z)

avg=np.mean(z)
print(avg)

a=np.arange(1,51)

print(a[a%3==0])

b=np.random.rand(4,4)

print(b)

print(np.sum(b))
print(np.max(b))
print(np.min(b))

c=np.reshape(a[:25],(5,5))

print(c)

print(c[1:4,1:4])

print(c.T)

d=np.where(c>15,c*2,c)

print(d)

print(np.sort(x))

print(np.unique(y))

print(np.std(x))
print(np.median(y))

m=np.array([[2,4,6],[1,3,5],[7,8,9]])
n=np.array([[9,8,7],[6,5,4],[3,2,1]])

print(m+n)
print(m*n)
print(np.dot(m,n))

print(np.linalg.det(m))

marks=np.array([45,67,89,32,90,76,54,88,21,95])

print(marks[marks>60])

print(np.mean(marks))
print(np.argmax(marks))

print(np.argmin(marks))

print(np.random.normal(50,10,15))

print(np.concatenate((x,y)))

print(np.split(a[:20],4))

print(np.zeros((3,3)))

print(np.ones((2,5)))

print(np.eye(4))

print(np.linspace(1,100,10))

print(np.cumsum(x))

print(np.corrcoef(x,y))

print("done")