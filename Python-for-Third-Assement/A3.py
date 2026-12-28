try:
    a = int(input('a: '))
    b = int(input('b: '))
    print(a / b)
except ZeroDivisionError:
    print('b zero nahi ho sakta')
except ValueError:
    print('Number daalo')

