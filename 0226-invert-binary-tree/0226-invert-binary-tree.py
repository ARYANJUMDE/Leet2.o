# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        if root==None:
            return None
        from collections import deque
        queue=deque([])
        queue.append(root)
        while len(queue)>0:
            i=len(queue)
            while i>0:
                t=queue.popleft()
                t.left,t.right=t.right,t.left
                if t.left!=None:
                    queue.append(t.left)
                if t.right!=None:
                    queue.append(t.right)
                i=i-1
        return root
        
        