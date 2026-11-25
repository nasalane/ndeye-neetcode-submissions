# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

    # def preorder(root):
    #     if root:
    #         print(root.val, end=" ")
    #         preorder(root.left)
    #         preorder(root.right)

    # def inorder(root):
    #     if root:
    #         inorder(root.left)
    #         print(root.val, end=" ")
    #         inorder(root.right)

    # def postorder(root):
    #     if root:
    #         postorder(root.left)
    #         postorder(root.right)
    #         print(root.val, end=" ")


class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        root = TreeNode(preorder[0])
        stack = [root]
        # in_idx: Points to the next node in inorder that has no more left children left to build.
        # When you do an inorder traversal on any binary tree, the very first time a node's value appears in inorder is right after all of its left-subtree nodes have already been visited (or immediately, if it has no left subtree).
        in_idx = 0
        for val in preorder[1:]:
            node = TreeNode(val)
            # inorder is still waiting on some earlier left-side node to finish. So stack[-1] is not at its inorder spot yet—meaning we are still allowed to keep going left from stack[-1]
            if stack[-1].val != inorder[in_idx]:
                stack[-1].left = node
            
            # inorder has now reached stack[-1]! In inorder order, reaching a node means its left subtree is completely finished.
            else:
                # last_popped = None
                while stack and stack[-1].val == inorder[in_idx]:
                    last_popped = stack.pop()
                    in_idx += 1
                last_popped.right = node

            stack.append(node)

        return root