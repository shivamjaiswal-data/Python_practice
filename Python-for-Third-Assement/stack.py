class node:
    def __init__(self, data):
        self.top = data
        self.next = None
class Stack:
    def __init__(self):
        self.top =None 
    def isempty(self):
        return self.top is None
    def push(self,data):
        data = node(data)
        self.top



        
