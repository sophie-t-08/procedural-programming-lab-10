class Node:
    def __init__(self, data):
        self.data = data
        self.right = None
        self.left = None

class Tree:
    def __init__(self):
        self.root = None
    def insert(self, node, key):
        if node is None:
            return Node(key)
        if key < node.data:
            node.left = self.insert(node.left, key)
        elif key > node.data:
            node.right = self.insert(node.right, key)
        return node
    def search(self, key):
        node  = self.root
        while node:
            if key == node.data:
                return node
            elif key < node.data:
                node = node.left
            else:
                node = node.right
        return False
    def height(self):
        if self.root is None:
            return 0
        else:
            return 1 + max(self.height(self.root.left), self.height(self.root.right))
    def minimum(self):
        if self.root is None:
            return None
        current = self.root
        while current.left is not None:
            current = current.left
        return current.data
    def maximum(self):
        if self.root is None:
            return None
        current = self.root
        while current.right is not None:
            current = current.right
        return current.data
    def inorder(self, root):
        current = root
        if current is None:
            return
        self.inorder(current.left)
        print(current.data)
        self.inorder(current.right)
    def preorder(self, root):
        current = root
        if current is None:
            return
        print(current.data)
        self.preorder(current.left)
        self.preorder(current.right)
    def postorder(self, root):
        current = root
        if current is None:
            return
        self.postorder(current.left)
        self.postorder(current.right)
        print(current.data)
    def plot(self):
        if self.root is None:
            return
        self._plot(self.root, 0, 0)

values = [50, 27, 16, 88, 34, 65, 52, 77, 93, 4, 29, 44, 92]
tree = Tree()

for x in values:
    tree.root = tree.insert(tree.root, x)
print(tree)
print("Inorder Traversal:", tree.inorder(tree.root))
print("Preorder Traversal:", tree.preorder(tree.root))
print("Postorder Traversal:", tree.postorder(tree.root))