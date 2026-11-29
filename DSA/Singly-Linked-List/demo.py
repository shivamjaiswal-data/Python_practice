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

    def delete(self, val):# THIS  DELETING IS FOR DELETING A VAL FROM LINKED LIST  
        temp = self.head
        if self.head.data == val:
            self.head = self.head.next
            return
        else:
            while(temp.next is not None):
                if temp.next.data == val:
                    temp.next = temp.next.next
                    return temp.next is None
                temp = temp.next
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
            print(temp.next.data)
            return
    def consecutive_sum(self): # THIS FOR ADDING A VALUES IN CONSECUTIVE ORDER 
        self.total_sum = 0 
        temp = self.head
        while temp is not None and temp.next is not None:
            self.total_sum = self.total_sum + temp.data 
            temp = temp.next.next
        if temp is not  None :
          self.total_sum = self.total_sum + temp.data 
          print("total sum is equal to ",self.total_sum)
        print("total sum is equal to ",self.total_sum)


    def total_sum(self): # THIS METHOD WILL ALSO CALCULATE SUM BUT IT WILL CALCULATE OF TOTAL SUM OF LINKED LIST 
        temp = self.head
        self.total_sum = 0
        while temp:
            self.total_sum = self.total_sum + temp.data
            temp = temp.next
        print("Total Sum of list ",self.total_sum) 
    def reverse_linked_list(self):
        
        prev = None
        temp = self.head

        while temp is not None:
            next_node = temp.next   # 1. Agle node ko safe rakhein
            temp.next = prev        # 2. Current node ka link peeche (prev) modein
            prev = temp             # 3. prev ko ek kadam aage badhayein
            temp = next_node        # 4. temp ko agle node par le jayein

        self.head = prev            # 5. Naya head update karein


    def mine_rev_linked(self):
        prev = None 
        temp = self.head 
        while temp:
            next_node = temp.next 
            temp.next = prev
            prev = temp 
            temp = next_node 
        self.head = prev
    def insert(self,val,pos):
         temp = self.head
         val= Node(val)
         p = 1
         while (p != pos-1 and temp is not None):
             p += 1 
             temp = temp.next
         val.next = temp.next
         temp.next = val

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

# obj.consecutive_sum()
# obj.total_sum()
# obj.reverse_linked_list()

# obj.display()
# obj.mine_rev_linked()

# obj.createlist([10,20,30,45,56])
obj.display()


