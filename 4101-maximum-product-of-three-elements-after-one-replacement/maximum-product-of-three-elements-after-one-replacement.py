class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        first = second = 0

        for num in nums:
            value = abs(num)

            if value > first:
                second = first
                first = value
            elif value > second:
                second = value

        return first * second * 100000