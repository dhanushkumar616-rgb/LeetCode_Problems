class Solution:
    def firstUniqChar(self, s: str) -> int:
        e=0
        for i in s:
            if s.count(i)==1:
                return e
            else:
                e+=1
        return -1