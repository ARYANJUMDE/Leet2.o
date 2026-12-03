# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def getAllElements(self, root1: TreeNode | None, root2: TreeNode | None) -> list[int]:
        from collections import deque
        if root1 is None and root2 is None:
            return []
        queue1=deque([])
        queue2=deque([])
        res1=[]
        if root1 is None:
            queue2.append(root2)
            while len(queue2)>0:
                p2=queue2.popleft()
                res1.append(p2.val)
                if p2.left!=None:
                    queue2.append(p2.left)
                if p2.right!=None:
                    queue2.append(p2.right)
            return sorted(res1)
        if root2 is None:
            queue1.append(root1)
            while len(queue1)>0:
                p1=queue1.popleft()
                res1.append(p1.val)
                if p1.left!=None:
                    queue1.append(p1.left)
                if p1.right!=None:
                    queue1.append(p1.right)
            return sorted(res1)
        else:
            queue1.append(root1)
            queue2.append(root2)
            while len(queue1)>0:
                p1=queue1.popleft()
                res1.append(p1.val)
                if p1.left!=None:
                    queue1.append(p1.left)
                if p1.right!=None:
                    queue1.append(p1.right)
            while len(queue2)>0:
                p2=queue2.popleft()
                res1.append(p2.val)
                if p2.left!=None:
                    queue2.append(p2.left)
                if p2.right!=None:
                    queue2.append(p2.right)
            return sorted(res1)


        