# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        def findLCA(node):
            if node is None:
                return None
            elif node == p or node == q:
                return node
            leftnode = findLCA(node.left)
            rightnode = findLCA(node.right)
            if leftnode is not None and rightnode is not None:
                return node
            else:
                if leftnode is not None:
                    return leftnode
                elif rightnode is not None:
                    return rightnode
                else:
                    return None
        return findLCA(root)