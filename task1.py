import avltree

def main():
    root = None
    keys = [10, 20, 30, 25, 28, 27, -1, 5, 7, 17, 33]

    root = avltree.extend(root, keys)
    print("AVL-Дерево:")
    print(root)

    print("Максимальне значення у дереві: ", max(root))

def max(root):
    if root.right == None:
        return root.key
    return max(root.right)


if __name__ == "__main__":
    main()


