class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        count = 0 
        for i in nums:
            digit_count = len(str(i))
            if digit_count % 2 == 0:
                count += 1
        return count
        