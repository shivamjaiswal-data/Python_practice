m = 72
if m >= 75:
    print('Distinction')
elif m >= 40:
    print('Pass')
else:
    print('Fail')

n = 7
for i in range(2, n):
    if n % i == 0:
        print('Not prime')
        break
else:
    print('Prime')

i = 0
while i < 5:
    i += 1
    if i == 2:
        continue
    if i == 4:
        break
    print(i)        # 1 3