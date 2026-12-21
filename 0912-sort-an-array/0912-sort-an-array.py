class Solution:
    def sortArray(self, nums: list[int]) -> list[int]:
        if len(nums) <= 1:
            return nums
        mid = len(nums) // 2
        left = self.sortArray(nums[:mid])
        right = self.sortArray(nums[mid:])
        a, i, j = [], 0, 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                a.append(left[i])
                i += 1
            else:
                a.append(right[j])
                j += 1
        return a + left[i:] + right[j:]