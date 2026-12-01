class Node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
class BST:
    def __init__(self):
        self.root=None

    def insert(self,data):
        new_node=Node(data)

        if self.root is None:
            self.root=new_node
            return
        temp=self.root

        while True:
            if data < temp.data:
                if temp.left is None:
                    temp.left=new_node
                    return
                temp=temp.left

            elif data >temp.data:
                if temp.right is None:
                    temp.right=new_node
                    return
                temp=temp.right
            else:
                print("Duplicate Value")
                return

    def inorder(self,root):
        if root is None:
            return

        self.inorder(root.left)
        print(root.data)
        self.inorder(root.right)
    
    def minimum(self):
        if self.root is None:
            print("Tree is empty")
            return
        temp=self.root

        while temp.left is not None:
            temp=temp.left

        print("Minimum data",temp.data)

    def maximum(self):
        if self.root is None:
            print("Tree Empty")
            return

        temp=self.root
        while temp.right is not None:
            temp=temp.right
        print("MAximum",temp.data)

    def tree_search(self,key):
        if self.root is None:
            print("Tree is empty")
            return

        temp=self.root

        while temp is not None:
            if temp.data == key:
                print("Value Found")
                return

            elif key < temp.data:
                temp=temp.left

            else:
                temp=temp.right

        print("Value Not Found")




tree=BST()
tree.insert(45)
tree.insert(78)
tree.insert(32)
tree.insert(89)
tree.insert(56)
tree.insert(92)
tree.insert(67)
tree.insert(34)
tree.insert(85)
tree.insert(73)
tree.insert(61)
tree.insert(98)
tree.insert(998)

tree.inorder(tree.root)
tree.minimum()
tree.maximum()
tree.tree_search(998)