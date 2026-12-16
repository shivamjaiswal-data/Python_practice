import numpy as np

x=np.random.randint(1,200,40)

print(x)

a=x.reshape(8,5)

print(a)

print(a[2:6,1:4])

print(np.flip(a))

print(np.flatten(a) if False else a.flatten())

print(np.sum(a))

print(np.mean(a,axis=0))

print(np.max(a,axis=1))

print(np.where(a%2==0,a,0))

print(np.unique(a))

print(np.sort(x))

print(np.count_nonzero(a>100))

print(np.cumsum(x))

print(np.random.choice(x,5))