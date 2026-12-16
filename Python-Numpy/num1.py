import numpy as np

a=np.random.randint(1,20,(4,4))
b=np.random.randint(1,20,(4,4))

print(a)
print(b)

c=a+b
d=a-b

print(c)
print(d)

print(a@b)

print(a.T)

print(np.trace(a))

print(np.diag(a))

print(np.sum(a,axis=0))
print(np.sum(a,axis=1))

print(np.linalg.det(a))
