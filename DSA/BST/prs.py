class node :
    def __init__(self,val):
        self.data = val
        self.left = None 
        self.right = None 
class BST:
    def __init__(self):
        self.root = None


    def append(self,val):
        new_node = node(val)
        
        if self.root == None :
            self.root = new_node
            return
        else:
            temp = self.root 
            parent = None
            while temp :
                parent = temp
                if temp.data > new_node.data :
                    temp = temp.left
                elif temp.data < new_node.data:
                    temp = temp.right
                else:
                    return 
            if new_node.data > parent.data :
                parent.right  = new_node
            else:
                parent.left = new_node 

    def inorder(self,curr):
        if curr is None :
            return 
        self.inorder(curr.left)
        print(curr.data ,end = " ")
        self.inorder(curr.right)

    def display(self):
        self.inorder(self.root)
        print()


obj = BST()
        

                    
obj.append(20)
obj.append(30)
obj.append(40)
obj.append(50)
obj.append(60)
obj.append(70)
obj.append(80)
obj.display()