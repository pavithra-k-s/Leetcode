class Solution:
    def frequencySort(self, nums: list[int]) -> list[int]:
        d= dict()
        for val in nums:
            d[val]= d.get(val,0)+1
        return sorted(nums,key = lambda x: (d[x],-x))

        