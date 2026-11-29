class stack :
    def __init__(self):
        self.list = []
    def push (self,next_element):
        self.list.append(next_element)

    def pop(self):
        self.list.pop()
    def is_empty(self):
        if len(self.x)== 0:
            print("Length of Stack is Empty") 
        else:
            print("Length of linked list is ", len(self.list))


    def peak(self):
        self.list[-1]

    def display(self):
        print(self.list)



    
obj = stack()
obj.push(10)
obj.push(20)
obj.push(30)
obj.push(40)
obj.push(50)
obj.push(60)
obj.pop()
obj.display()