class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        if self.root is None:
            self.root = Node(value)
        else:
            self._insert_recursive(self.root, value)

    def _insert_recursive(self, node, value):
        if value < node.value:
            if node.left is None:
                node.left = Node(value)
            else:
                self._insert_recursive(node.left, value)
        else:
            if node.right is None:
                node.right = Node(value)
            else:
                self._insert_recursive(node.right, value)

    def find_min(self):
        if self.root is None:
            return None
        return self._find_min_recursive(self.root)

    def _find_min_recursive(self, node):
        if node.left is None:
            return node.value
        return self._find_min_recursive(node.left)

    def find_min_iterative(self):
        if self.root is None:
            return None
        
        current = self.root
        while current.left is not None:
            current = current.left
        
        return current.value

    def find_max(self):
        if self.root is None:
            return None
        return self._find_max_recursive(self.root)

    def _find_max_recursive(self, node):
        if node.right is None:
            return node.value
        return self._find_max_recursive(node.right)

    def find_max_iterative(self):
        if self.root is None:
            return None
        
        current = self.root
        while current.right is not None:
            current = current.right
        
        return current.value



if __name__ == "__main__":
    bst = BinarySearchTree()
    
    values = [50, 30, 70, 20, 40, 60, 80]
    for value in values:
        bst.insert(value)
    
    print("Значення в дереві:", values)
    print()
    
    min_recursive = bst.find_min()
    print(f"Найменше значення (рекурсивно): {min_recursive}")
    
    min_iterative = bst.find_min_iterative()
    print(f"Найменше значення (ітеративно): {min_iterative}")
    
    max_recursive = bst.find_max()
    print(f"Найбільше значення (рекурсивно): {max_recursive}")
    
    max_iterative = bst.find_max_iterative()
    print(f"Найбільше значення (ітеративно): {max_iterative}")
    
    print()
    empty_tree = BinarySearchTree()
    print(f"Найменше значення в порожному дереві: {empty_tree.find_min()}")
    
    single_tree = BinarySearchTree()
    single_tree.insert(42)
    print(f"Найменше значення в дереві з одним вузлом: {single_tree.find_min()}")
