class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


def get_height(node):
    if node is None:
        return 0
    return node.height


def get_balance(node):
    if node is None:
        return 0
    return get_height(node.left) - get_height(node.right)


def update_height(node):
    node.height = 1 + max(get_height(node.left), get_height(node.right))


def rotate_right(y):
    x = y.left
    middle = x.right

    x.right = y
    y.left = middle

    update_height(y)
    update_height(x)
    return x


def rotate_left(x):
    y = x.right
    middle = y.left

    y.left = x
    x.right = middle

    update_height(x)
    update_height(y)
    return y


def insert(root, key):
    if root is None:
        return Node(key)

    if key < root.key:
        root.left = insert(root.left, key)
    elif key > root.key:
        root.right = insert(root.right, key)
    else:
        return root

    update_height(root)
    balance = get_balance(root)

    if balance > 1 and key < root.left.key:
        print("Left Left case at node", root.key, "-> right rotation")
        return rotate_right(root)

    if balance < -1 and key > root.right.key:
        print("Right Right case at node", root.key, "-> left rotation")
        return rotate_left(root)

    if balance > 1 and key > root.left.key:
        print("Left Right case at node", root.key,
              "-> left rotation on", root.left.key,
              "then right rotation on", root.key)
        root.left = rotate_left(root.left)
        return rotate_right(root)

    if balance < -1 and key < root.right.key:
        print("Right Left case at node", root.key,
              "-> right rotation on", root.right.key,
              "then left rotation on", root.key)
        root.right = rotate_right(root.right)
        return rotate_left(root)

    return root


def inorder(root):
    if root is not None:
        inorder(root.left)
        print(root.key, end=" ")
        inorder(root.right)


def preorder(root):
    if root is not None:
        print(root.key, end=" ")
        preorder(root.left)
        preorder(root.right)


root = None
keys = [10, 20, 30, 40, 50, 25]

for key in keys:
    print("Inserting", key)
    root = insert(root, key)

print("\nInorder traversal :", end=" ")
inorder(root)

print("\nPreorder traversal:", end=" ")
preorder(root)
print()
print("Root of the tree  :", root.key)