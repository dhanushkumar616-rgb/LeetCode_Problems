class Solution:

  def subsetXORSum(self, nums: list[int]) -> int:
    total_or = 0
    for num in nums:
      total_or |= num

    
    return total_or << (len(nums) - 1)