a = list(map(int,input("Enter numbers: ").split()))

def merge(a):
    if len(a) <= 1:
        return a
    m = len(a)//2
    l = merge(a[:m])
    r = merge(a[m:])
    res = []
    i = j = 0
    while i < len(l) and j < len(r):
        if l[i] < r[j]:
            res.append(l[i])
            i += 1
        else:
            res.append(r[j])
            j += 1

    res += l[i:]
    res += r[j:]

    return res

print("Sorted:",merge(a))