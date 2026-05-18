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

    def sum_all(self):
        if self.root is None:
            return 0
        return self._sum_recursive(self.root)

    def _sum_recursive(self, node):
        if node is None:
            return 0
        
        return node.value + self._sum_recursive(node.left) + self._sum_recursive(node.right)

    def sum_all_iterative(self):
        if self.root is None:
            return 0
        
        total_sum = 0
        stack = [self.root]
        
        while stack:
            node = stack.pop()
            total_sum += node.value
            
            if node.right is not None:
                stack.append(node.right)
            if node.left is not None:
                stack.append(node.left)
        
        return total_sum

    def sum_all_iterative_queue(self):
        if self.root is None:
            return 0
        
        from collections import deque
        
        total_sum = 0
        queue = deque([self.root])
        
        while queue:
            node = queue.popleft()
            total_sum += node.value
            
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
        
        return total_sum

    def inorder_traversal(self):
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node, result):
        if node is None:
            return
        self._inorder_recursive(node.left, result)
        result.append(node.value)
        self._inorder_recursive(node.right, result)


if __name__ == "__main__":
    bst = BinarySearchTree()
    
    values = [50, 30, 70, 20, 40, 60, 80, 10, 25, 35]
    for value in values:
        bst.insert(value)
    
    print("Знаходження суми всіх значень в дереві:")
    
    inorder = bst.inorder_traversal()
    print(f"Значення в дереві (In-order): {inorder}")
    print(f"Кількість вузлів: {len(inorder)}")
    
    sum_recursive = bst.sum_all()
    print(f"Сума всіх значень (рекурсивно): {sum_recursive}")
    
    sum_iterative_stack = bst.sum_all_iterative()
    print(f"Сума всіх значень (ітеративно зі стеком): {sum_iterative_stack}")
    
    sum_iterative_queue = bst.sum_all_iterative_queue()
    print(f"Сума всіх значень (ітеративно з чергою): {sum_iterative_queue}")
    
    manual_sum = sum(inorder)
    print(f"Сума за допомогою Python sum(): {manual_sum}")
    
    print("Всі методи дали однаковий результат!" if (
        sum_recursive == sum_iterative_stack == sum_iterative_queue == manual_sum
    ) else "Результати відрізняються!")
    
    print("Тестування граничних випадків:")
    
    empty_tree = BinarySearchTree()
    print(f"Сума в порожному дереві: {empty_tree.sum_all()}")
    
    single_tree = BinarySearchTree()
    single_tree.insert(42)
    print(f"Сума в дереві з одним вузлом (42): {single_tree.sum_all()}")
    
    negative_tree = BinarySearchTree()
    negative_values = [0, -5, 5, -10, -3, 3, 8]
    for value in negative_values:
        negative_tree.insert(value)
    print(f"Значення з від'ємними числами: {negative_tree.inorder_traversal()}")
    print(f"Сума: {negative_tree.sum_all()}")
