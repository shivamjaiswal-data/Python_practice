# def facto(num):
#    a =  facto(num-1)*num if num > 1 else 1
#    return  a
# print(facto(12))


def fib(n):
    a=0
    b=1
    for i in range(n):
        a, b = b, a+b
        print(a)

fib(5)