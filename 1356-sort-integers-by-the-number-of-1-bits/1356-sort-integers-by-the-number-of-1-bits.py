class Solution:
    def sortByBits(self, arr: list[int]) -> list[int]:
        def sorting_key(x):
            return (bin(x).count('1'), x)

        arr.sort(key=sorting_key)
        return arr
        