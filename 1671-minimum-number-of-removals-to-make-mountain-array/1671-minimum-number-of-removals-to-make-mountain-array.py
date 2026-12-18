
from bisect import bisect_left

class Solution:
    def minimumMountainRemovals(self, nums: List[int]) -> int:
        n = len(nums)

        def getLIS(arr):
            dp = []
            result = []

            for num in arr:
                pos = bisect_left(dp, num)

                if pos == len(dp):
                    dp.append(num)
                else:
                    dp[pos] = num

                result.append(pos + 1)

            return result

        left = getLIS(nums)
        right = getLIS(nums[::-1])[::-1]

        max_mountain = 0

        for i in range(1, n - 1):
            if left[i] > 1 and right[i] > 1:
                max_mountain = max(
                    max_mountain,
                    left[i] + right[i] - 1
                )

        return n - max_mountain
