class node :
    def __init__(self,val):
        self.data = val
        self.left = None
        self.right = None
class BSt :
    def __init__(self):
        self.root = None
# s1 = n1()
# s1.val = n1(20)
# print(s1.val)
    def insert(self,new_node):
        n1 = node(new_node)
        if self.root == None:
            self.root = n1
            return
        else :
            t1  = self.root
            parent  = None
            while t1:
                parent = t1 
                if n1.data < t1.data:
                    t1 = t1.left
                elif n1.data > t1.data:
                    t1  = t1.right
                else:
                    return 
            if n1.data > parent.data:
                parent.right  = n1
            else:
                parent.left = n1

        

    # def display(self):
    #     t1 = self.root 
    #     while t1 :
    #         print(t1.data)
    #         t1= t1.left
    #         t1 = t1.right 

    def inorder(self, curr):
        if curr is None:
            return
        self.inorder(curr.left)        # 1. Visit left subtree
        print(curr.data, end=" ")      # 2. Print current node
        self.inorder(curr.right)       # 3. Visit right subtree

    def display(self):
        self.inorder(self.root)
        print() 

                



s1 = BSt()
s1.insert(20)
s1.insert(30)
s1.insert(40)
s1.insert(50)
s1.insert(60)
s1.insert(70)
s1.display()