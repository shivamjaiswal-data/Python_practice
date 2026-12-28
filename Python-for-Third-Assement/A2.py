with open('file.txt', 'w') as f:
    f.write('Hello my naame Blahh , iknnow blahh ')
    # f.writelines()
with open('a.txt') as f:
    print(f.read(5))       # Hello
    print(f.tell())        # 5
    f.seek(0)
    print(f.readline())    # pehli line
    print(f.readlines())
        
