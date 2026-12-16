class Solution:
    def relativeSortArray(self, arr1: list[int], arr2: list[int]) -> list[int]:
        freq = {}

        for i in arr1:
            if i in freq:
                freq[i] += 1
            else:
                freq[i] = 1

        ans = []

        for i in arr2:
            ans = ans + [i] * freq[i]

        remaining = []

        for i in freq.keys():
            if i not in arr2:
                remaining = remaining + [i] * freq[i]

        remaining.sort()

        return ans + remaining