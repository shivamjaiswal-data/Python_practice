class Node :
    def __init__(self,val):
        self.data = val 
        self.next = None

class Singly:
    def __init__(self):
        self.head  = None 
    def append(self,value ):
        temp = Node(value)
        if self.head  == None:
            self.head = temp 
        else :
            t1 = self.head 
            while t1.next:
                t1 =  t1.next 
            t1.next = temp 


    def count (self):
        count  = 0 
        t1 = self.head 
        while t1:
            count = count +1
            t1 = t1.next
        print("Total Node is :" , count )

    def delete(self,value):
        
        if self.head.data  == value :
            self.head  = self.head.next 
            return 
        else:
            t1 = self.head 
            while t1.next :

                if t1.next.data == value :
                    t1.next = t1.next.next
                t1 = t1.next

    def delfrommiddle(self):
        t1 = self.head 
        T2 = self.head.next.next
        while T2 and T2.next :
            t1 = t1.next
            T2 = T2.next.next
        t1.next = t1.next.next

    def rev(self):
        prev = None 
        temp = self.head
        
        while temp :
            next_node = temp.next
            temp.next = prev
            prev = temp
            temp = next_node

        self.head = prev


    def con_sum(self):
        current = self.head
        while current and current.next:
            # print(current.data + current.next.data)
            
            current = current.next
        




                





    def print(self):
        t1 =self.head 
        while t1 :
            print(t1.data, end = "->")
            t1 =t1.next
        print(t1)

obj = Singly()
obj.append(10)
obj.append(20)
obj.append(30)
obj.append(40)
obj.append(50)
obj.append(60)


obj.count()
# obj.delete(30)
# obj.delfrommiddle()
obj.rev()
obj.print()
obj.con_sum()




       