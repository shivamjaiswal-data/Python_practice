class stack :
    def __init__(self,data):
        self.data = data
        self.next = None

class Stack :
    def __init__(self):
        self.top  = None

    def push( self,new_node):
        temp = stack(new_node)
        if self.isempty:
            print("Stack is Empty")
        else:
            temp.next = self.top 
            self.top = new_node
    def display(self):
        if self.isempty():
            