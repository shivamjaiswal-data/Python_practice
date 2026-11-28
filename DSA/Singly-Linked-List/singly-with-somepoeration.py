class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class singlylinked :
    def __init__(self):
        self.head = None
    def append (self,data): # THIS METHOD IS FOR APPENDING A FUNCTION 
        temp = Node(data)
        if self.head is None:
            self.head = temp
        else:
            t1 = self.head
            while(t1.next != None):
                t1 = t1.next

            t1.next = temp
    def createlist(self,values):
        head =None
        temp = None
        for val in values:
            new_node = Node(val)
            if head == None:
                head = new_node
                temp = new_node
            else:
                temp.next = new_node
                temp = temp.next
        return head

                
                
        


    def display(self):
        temp = self.head
        while(temp != None):
            print(temp.data , end=" -> ")
            temp = temp.next
        print(temp)
        

obj = singlylinked()
# obj.append(1)
# obj.append(2)
# obj.append(3)
# obj.append(4)
# obj.append(5)
# obj.append(6)
# obj.append(7)
# obj.append(8)
obj.createlist([10,20,30,45,56])
obj.display()
