# Функція пошуку найбільшого значення

# Ітеративний підхід
def find_max(root):
    # 1. Перевірка на порожнє дерево
    if root is None:
        return None  # Або raise ValueError("Дерево порожнє")

    current = root
    
    # 2. Рухаємося вправо до кінця
    while current.right:
        current = current.right

    # 3. Повертаємо значення найправішого вузла
    return current.val


# Рекурсивний підхід
def find_max_recursive(root):
    if root is None:
        return None
    
    # Базовий випадок: якщо справа нічого немає, максимум знайдено
    if root.right is None:
        return root.val
        
    # Рекурсивний крок: пошук далі справа
    return find_max_recursive(root.right)


# Приклад реалізації
class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key  

# Функція для вставки вузлів 
def insert(root, key):
    if root is None:
        return Node(key)
    else:
        if key < root.val:
            root.left = insert(root.left, key)
        else:
            root.right = insert(root.right, key)
    return root

def find_max(root):
    if root is None:
        return None

    current = root

    while current.right:
        current = current.right

    return current.val

# Перевірка роботи 

root = Node(20)
keys = [10, 30, 5, 15, 40, 35]

for key in keys:
    insert(root, key)

max_val = find_max(root)

print(f"Елементи дерева: [20, {', '.join(map(str, keys))}]")
print(f"Найбільше значення в дереві: {max_val}")