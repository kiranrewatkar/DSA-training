#Types of Binary Tree
'''
-Full Binary Tree : 
                    Each node has either 0 or 2 children, or 
                    NO node has single child.
-Complete Binary Tree:
                    All levels except possibly the last are completely filled, and 
                    all nodes in the last level are filled from left to right.
-Perfect Binary Tree:
                    All internal nodes have two nodes and 
                    all leaf nodes are at the same level.
-Balanced Binary Tree:
'''
#Operations on Tree
'''Traversal of Binary Search Tree
Pre-Order: Root-L-R
In-Order: L-Root-R
Post-Order: L-R-Root
'''
#Binary Search Tree:
'''Insert'''

# BST Node Class
class BSTNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# Insert into BST
def insertNode(rootNode, nodeValue):
    if rootNode.data is None:
        rootNode.data = nodeValue
        return
    elif nodeValue <= rootNode.data:
        if rootNode.left is None:
            rootNode.left = BSTNode(nodeValue)
        else:
            insertNode(rootNode.left, nodeValue)
    else:
        if rootNode.right is None:
            rootNode.right = BSTNode(nodeValue)
        else:
            insertNode(rootNode.right, nodeValue)


# Traversals
def preOrderTraversal(rootNode):
    if rootNode is None or rootNode.data is None:
        return
    print(rootNode.data, end=" ")
    preOrderTraversal(rootNode.left)
    preOrderTraversal(rootNode.right)


def inOrderTraversal(rootNode):
    if rootNode is None or rootNode.data is None:
        return
    inOrderTraversal(rootNode.left)
    print(rootNode.data, end=" ")
    inOrderTraversal(rootNode.right)


def postOrderTraversal(rootNode):
    if rootNode is None or rootNode.data is None:
        return
    postOrderTraversal(rootNode.left)
    postOrderTraversal(rootNode.right)
    print(rootNode.data, end=" ")


def levelOrderTraversal(rootNode):
    if rootNode is None or rootNode.data is None:
        return
    queue = deque([rootNode])
    while queue:
        node = queue.popleft()
        print(node.data, end=" ")
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)


# Search in BST
def searchNode(rootNode, nodeValue):
    if rootNode is None or rootNode.data is None:
        return False
    if rootNode.data == nodeValue:
        return True
    elif nodeValue < rootNode.data:
        return searchNode(rootNode.left, nodeValue)
    else:
        return searchNode(rootNode.right, nodeValue)


# Build the tree and test
if __name__ == "__main__":
    root = BSTNode(None)

    insertNode(root, 70)
    insertNode(root, 50)
    insertNode(root, 90)
    insertNode(root, 30)
    insertNode(root, 60)
    insertNode(root, 20)
    insertNode(root, 40)
    insertNode(root, 10)
    insertNode(root, 80)
    insertNode(root, 100)

    print("Pre-order:")
    preOrderTraversal(root)
    print()

    print("In-order:")
    inOrderTraversal(root)
    print()

    print("Post-order:")
    postOrderTraversal(root)
    print()

    print("Level-order:")
    levelOrderTraversal(root)
    print()

    # # Example search
    # target = 40
    # if searchNode(root, target):
    #     print(f"{target} found in tree.")
    # else:
    #     print(f"{target} not found in tree.")