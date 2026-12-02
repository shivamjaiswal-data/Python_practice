class node :
    def __init__(self,val):
        self.data = val
        self.next = None

class stack:
    def __init__(self):
        self.top = None


    def isempty(self):
        return self.top is None


    def push (self,val):
        new_node = node(val)
        new_node.next = self.top 
        self.top = new_node


    def print(self):
        if self.isempty():
            print("Stack is Empty")
        else:
            temp = self.top
            while temp: 
              print(temp.data)
              temp = temp.next 

    def rev(self):
        if self.isempty():
            return
        temp = self.top
        while temp:
            new_stk.push(temp.data)
            temp = temp.next

obj = stack()
new_stk = stack()
obj.push(10)
obj.push(20)
obj.push(30)
obj.push(40)
obj.push(50)
obj.push(60)
obj.push(70)
obj.print()
obj.rev()
new_stk.print()

    
