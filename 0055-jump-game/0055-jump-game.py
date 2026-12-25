class Solution:
    def canJump(self, nums: list[int]) -> bool:
        furthest = 0

        for i in range(len(nums)):
            if i > furthest: return False
            if furthest >= len(nums) - 1: return True

            if furthest < i + nums[i]:
                furthest = i + nums[i]