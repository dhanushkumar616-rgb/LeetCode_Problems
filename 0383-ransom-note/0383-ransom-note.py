class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        if len(ransomNote) > len(magazine):
            return False
            
        for letter in set(ransomNote):
            if magazine.count(letter) < ransomNote.count(letter):
                return False
                
        return True