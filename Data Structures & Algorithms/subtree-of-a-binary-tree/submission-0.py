# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def checkMatch(node, node2):
            if node is None and node2 is None:
                return True
            elif node is None and node2 is not None:
                return False
            elif node is not None and node2 is None:
                return False
            if node.val != node2.val:
                return False
            return checkMatch(node.left, node2.left) and checkMatch(node.right, node2.right)
        def goDownTree(node):
            if node is None:
                return False
            if checkMatch(node, subRoot) == True:
                return True
            return goDownTree(node.left) or goDownTree(node.right)
        return goDownTree(root)

            
            