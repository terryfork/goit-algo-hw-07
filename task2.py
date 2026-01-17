import avltree

def main():
    root = None
    keys = [10, 20, 30, 25, 28, 27, -1, 5, 7, 17, 33]

    root = avltree.extend(root, keys)
    print("AVL-Дерево:")
    print(root)

    print("Мінімальне значення у дереві: ", min(root))

def min(root):
    if root.left == None:
        return root.key
    return min(root.left)


if __name__ == "__main__":
    main()


