class node:
    def __init__(self,val, id ):
        self.data = val 
        self.id = id
        self.next  =  None 

class stack :
    def __init__(self):
        self.top = None 
    def isempty(self):
        return self.top is None 


    def push (self, val, id):
        next_node = node(val, id)
        next_node.next = self.top
        self.top = next_node 


    def pop(self):
        if self.isempty():
            print("Stack is empty")
        else:
            temp = self.top
            print("popped item :", temp.data)
            self.top = self.top.next 
            temp = None


    def print(self):
        if self.isempty():
            print("stack is empty")
        else:
            print("Stack contains ")
            temp = self.top
            while temp : 
             print("Data:", temp.data,"\nID:", temp.id)
             print()
             temp  = temp.next 


obj = stack()
obj.push(10, 1)
obj.push(20, 2)
obj.push(30, 2)
obj.push(40, 2)
obj.push(50, 2)
obj.push(60, 2)
obj.print()

    


        
    

    