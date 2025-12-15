# Функція визначення суми всіх значень

# Рекурсивний підхід
def get_sum(root):
    # Базовий випадок: якщо вузол порожній, його внесок у суму = 0
    if root is None:
        return 0
    
    # Рекурсивний крок:
    return root.val + get_sum(root.left) + get_sum(root.right)


# Ітеративний підхід
def get_sum_iterative(root):
    if root is None:
        return 0

    total_sum = 0
    stack = [root] # Список як стек

    while stack:
        current = stack.pop()
        total_sum += current.val

        # Якщо є діти, додаємо їх у стек для подальшої обробки
        if current.left:
            stack.append(current.left)
        if current.right:
            stack.append(current.right)
            
    return total_sum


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

# Функція суми (рекурсивна)
def get_sum(root):
    if root is None:
        return 0
    return root.val + get_sum(root.left) + get_sum(root.right)

# Структура дерева 
#       20
#      /  \
#    10    30
#   /  \
#  5   15

root = Node(20)
keys = [10, 30, 5, 15]

for key in keys:
    insert(root, key)

result = get_sum(root)
print(f"Сума всіх значень у дереві: {result}") 
# Розрахунок: 20 + 10 + 30 + 5 + 15 = 80