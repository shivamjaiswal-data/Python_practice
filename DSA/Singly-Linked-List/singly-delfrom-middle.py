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

    def deletefromiddle(self):  # THIS FUNCTION WILL DO DELETION IN MIDDLE FORM A LINKED LIST 
       
        # if self.head.next.next == None:
        #     print("Linked list have only two length")
        # elif self.head.next.next.next == None :
        #     self.head.next = self.head.next.next
        if self.head == None  :
            print(self.head)
        

        else:
            temp = self.head 
            temp2 = self.head.next.next 
            while temp2 is not None and temp2.next :
                temp = temp.next 
                temp2 = temp2.next.next
            temp.next = temp.next.next
            return



   
             
             
    


    def display(self):
        temp = self.head
        while(temp != None):
            print(temp.data , end=" -> ")
            temp = temp.next
        print(temp)
    

obj = singlylinked()
obj.append(1)
obj.append(2)
obj.append(3)
obj.append(4)
obj.append(5)
obj.append(6)
obj.append(7)
obj.append(8)
# obj.insert(14,4)
# obj.delete(3)
# obj.display()
obj.deletefromiddle()




obj.display()
