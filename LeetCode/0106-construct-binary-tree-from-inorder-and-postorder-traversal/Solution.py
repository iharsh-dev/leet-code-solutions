# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:

        pos = {val:i for i,val in enumerate(inorder)}

        def function(left,right):
            if left > right:
                return None

            root_value = postorder.pop()
            root = TreeNode(root_value)

            mid = pos[root_value]
            
            root.right = function(mid + 1,right)
            root.left = function(left,mid - 1)

            return root

        return function(0,len(inorder) - 1)
        
