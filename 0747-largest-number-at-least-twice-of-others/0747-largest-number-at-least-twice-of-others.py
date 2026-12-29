class Solution:
    def dominantIndex(self, nums: list[int]) -> int:
        large = max(nums)
        idx = nums.index(large)
        for i in nums:
            if i != large and large < 2 * i:
                return -1
        return idx