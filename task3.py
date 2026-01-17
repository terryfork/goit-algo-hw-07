import avltree

def main():
    root = None
    keys = [10, 20, 30, 25, 28, 27, -1, 5, 7, 17, 33]

    root = avltree.extend(root, keys)
    print("AVL-Дерево:")
    print(root)

    print("Сума значень у дереві: ", sum(root))

def sum(root):
    if root == None:
        return 0
    return root.key + sum(root.left) + sum(root.right)


if __name__ == "__main__":
    main()


