class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        nums = set(nums)
        sort = sorted(nums, reverse = True)

        if len(nums) < 3:
            return sort[0]
        else:
            return sort[2]