class node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, new_):
        new_node = node(new_)

        if self.root is None:
            self.root = new_node
            return

        temp = self.root
        while True:
            # Fixed: Compare new_node.data (integer/value), not the node object itself
            if new_node.data < temp.data:
                if temp.left is None:
                    temp.left = new_node
                    return
                else:
                    temp = temp.left
            else:
                if temp.right is None:
                    temp.right = new_node
                    return
                temp = temp.right

    # Inorder: Left -> Root -> Right (Prints in sorted ascending order)
    def inorder(self, temp):
        if temp is not None:
            self.inorder(temp.left)
            print(temp.data, end=" ")
            self.inorder(temp.right)

    # Preorder: Root -> Left -> Right
    def preorder(self, temp):
        if temp is not None:
            print(temp.data, end=" ")
            self.preorder(temp.left)
            self.preorder(temp.right)


# --- Testing the code ---
tree = BST()
tree.insert(50)
tree.insert(30)
tree.insert(70)
tree.insert(20)
tree.insert(40)

print("Inorder traversal:")
tree.inorder(tree.root)    # Output: 20 30 40 50 70

print("\nPreorder traversal:")
tree.preorder(tree.root)   # Output: 50 30 20 40 70
