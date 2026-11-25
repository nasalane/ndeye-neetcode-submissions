# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True
        stack = [(root, float("-inf"), float("inf"))]

        while(stack):
            # low and high are the allowed value range (low < node.val < high) for the current node based on its ancestors.
            # How They Update as You Move Down
            # Go left: Everything in a left subtree must be smaller than the current node, so high becomes node.val (low stays the same).
            # Go right: Everything in a right subtree must be larger than the current node, so low becomes node.val (high stays the same).
            node, low, high = stack.pop()
            if not (low < node.val < high):
                return False
            if node.right:
                stack.append((node.right, node.val, high))

            if node.left:
                stack.append((node.left, low, node.val))

        return True