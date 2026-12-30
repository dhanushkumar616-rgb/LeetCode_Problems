from typing import Optional

class Solution:
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:
        stack = []
        curr = root
        prev = None
        min_diff = float('inf')
        
        while curr or stack:
            # Go as far left as possible
            while curr:
                stack.append(curr)
                curr = curr.left
                
            curr = stack.pop()
            
            if prev is not None:
                min_diff = min(min_diff, curr.val - prev)
            prev = curr.val
            
            curr = curr.right
            
        return min_diff