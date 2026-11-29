# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deepestLeavesSum(self, root: TreeNode | None) -> int:
        from collections import deque
        queue=deque([])
        queue.append(root)
        result=[]
        while len(queue)>0:
            x=[]
            t=len(queue)
            while t>0:
                o=queue.popleft()
                x.append(o.val)
                if o.left!=None:
                    queue.append(o.left)
                if o.right!=None:
                    queue.append(o.right)
                t=t-1
            result.append(x)
        return sum(result[-1])
            
        