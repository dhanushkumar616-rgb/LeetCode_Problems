class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        s=list(magazine)
        l=list(ransomNote)
        for i in l:
            if i in s:
                s.remove(i)
            else:
                return False
        return True