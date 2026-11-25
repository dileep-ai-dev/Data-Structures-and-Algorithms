# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        
        self.max_path_sum=float("-inf")

        def max_path(node):

            if node is None:
                return 0
            
            left_sum=max(0,max_path(node.left))
            right_sum=max(0,max_path(node.right))

            self.max_path_sum=max(self.max_path_sum,left_sum+right_sum+node.val)

            return node.val+max(left_sum,right_sum)

        max_path(root)
        return self.max_path_sum
        