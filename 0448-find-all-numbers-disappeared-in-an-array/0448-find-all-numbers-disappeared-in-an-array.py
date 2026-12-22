class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        s=set(nums)
        l=[]
        for n in range(1,len(nums)+1):
            if n not in s:
                l.append(n)
        return l