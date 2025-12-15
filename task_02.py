# Функція пошуку найменшого значення

def find_min(root):
    if root is None:
        return None
    current = root

    while current.left:
        current = current.left
    return current.val


# Приклад реалізації
class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key

def insert(root, key):
    if root is None:
        return Node(key)
    if key < root.val:
        root.left = insert(root.left, key)
    else:
        root.right = insert(root.right, key)
    return root


root = Node(20)
keys = [10, 30, 5, 15, 40, 35]
# Структура дерева:
#       20
#      /  \
#    10    30
#   /  \     \
#  5   15     40
#            /
#           35

for key in keys:
    insert(root, key)

print(f"Елементи дерева: [20, {', '.join(map(str, keys))}]")
print(f"Мінімальне значення: {find_min(root)}")  # Очікується: 5
