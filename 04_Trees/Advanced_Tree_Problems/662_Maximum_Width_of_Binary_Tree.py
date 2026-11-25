# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def widthOfBinaryTree(self, root: TreeNode | None) -> int:

        max_width=0

        stack=deque([(root,1)])

        while stack:
            n=len(stack)
            left_index=stack[0][1]

            for _ in range(n):
                node,idx=stack.popleft()
                right_index=idx

                if node.left:
                    stack.append((node.left,2*idx))
                if node.right:
                    stack.append((node.right,2*idx + 1))

            max_width=max(max_width,right_index-left_index+1)
        return max_width




        