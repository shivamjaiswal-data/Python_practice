import numpy as np

data=np.random.randint(20,100,30)

print(data)

print(np.mean(data))
print(np.median(data))
print(np.var(data))

high=data[data>70]
low=data[data<40]

print(high)
print(low)

data[data<30]=30

print(data)

print(np.sort(data))
print(np.unique(data))
print(np.percentile(data,90))