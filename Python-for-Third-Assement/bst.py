class node :
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None


class BST :
    def __init__(self):
        self.root = None

    def insert(self,new_):
        new_node = node(new_)

        if self.root is None :
            self.root = new_node
            return
        temp = self.root
        while True:
            if new_node < temp.data :
                if temp.left is None:
                    temp.left = new_node
                    return 
                else:
                    temp  = temp.left 
            else:
                if temp.right is None:
                    temp.right = new_node
                    return 
                temp = temp.right 
            