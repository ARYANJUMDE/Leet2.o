# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:
        from collections import deque
        queue=deque([])
        queue.append(root)
        result=[]
        while len(queue)>0:
            t=queue.popleft()
            result.append(t.val)
            if t.left!=None:
                queue.append(t.left)
            if t.right!=None:
                queue.append(t.right)
        result=sorted(result)
        min_res=float('inf')
        for i in range(len(result)-1):
            u=abs(result[i]-result[i+1])
            if u<min_res:
                min_res=u
        return min_res
        