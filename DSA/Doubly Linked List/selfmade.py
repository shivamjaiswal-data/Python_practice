class Node:
    def __init__(self,data):
        self.data = data
        self.Next = None
        self.prev = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def append(self,data):
        temp = Node(data)
        if self.head == None:
            self.head = temp 

        else:
            t1 = self.head 
            while t1.Next is not None:
                t1 = t1.Next
            t1.Next = temp 
            temp.prev = t1
        


    def display(self):
        temp = self.head 
        while temp:
            print(temp.data, end =" --> " )
            if temp.prev :
             print("temp.prev.data")
            else:
                print(None)
            temp = temp.Next
        print(temp)
obj = DoublyLinkedList()
obj.append(10)
obj.append(20)
obj.append(30)
obj.append(40)
obj.append(50)
obj.append(60)
obj.append(70)
obj.display()



