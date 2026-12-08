import itertools

class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        prefix = list(itertools.accumulate(nums))
        smallest = (prefix[-1], n)
        for i in range(n):
            before = prefix[i] // (i + 1)
            after = (prefix[-1] - prefix[i]) // (n - i - 1) if i < n - 1 else 0
            avg = abs(before - after)
            smallest = min(smallest, (avg, i))
        return smallest[1]