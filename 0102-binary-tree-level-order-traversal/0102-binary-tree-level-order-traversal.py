# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
'''
If root is NULL
    return []

Create a Queue

Push root into Queue

Create answer list

While Queue is not empty

    Find current queue size

    Create empty level list

    Repeat size times

        Remove front node

        Add node value to level

        If left child exists
            Push left child

        If right child exists
            Push right child

    Add level list to answer

Return answer
'''
from collections import deque
class Solution(object):
    def levelOrder(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[List[int]]
        """
        if not root:
            return []
        
        q = deque([root])
        ans = []

        while q:
            n = len(q)
            level = []

            for _ in range(n):
                node = q.popleft()
                level.append(node.val)

                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            ans.append(level)
        return ans





        