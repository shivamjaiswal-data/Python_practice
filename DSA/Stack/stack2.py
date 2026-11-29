class node:
    def __init__(self, val):
        self.val = val
class stack:
    def __init__(self):
        self.top = None
        self.size  = 0 
    def push (self,new_node):
        new_node = node(new_node) 
        new_node.next = self.top
        self.top = new_node

    def display(self):
        temp = self.top
        # while temp:
        #     print(temp.val)
        #     temp = temp.next
        print(temp.next.next.val)

obj = stack()
obj.push(10)
obj.push(20)
obj.push(30)
obj.push(40)
obj.push(50)
obj.push(60)
obj.display()





