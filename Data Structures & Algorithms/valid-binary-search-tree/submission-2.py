# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def checkValid(node, low, high):
            if node is None:
                return True
            
            if not low < node.val < high:
                return False
            if checkValid(node.left, low, node.val) and checkValid(node.right, node.val, high):
                return True
            else:
                return False

        return checkValid(root, float("-inf"), float("inf"))