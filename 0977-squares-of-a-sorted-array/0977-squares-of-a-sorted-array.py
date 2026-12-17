class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        ans=[]
        for i in nums:
            ans.append(i*i)
            ans.sort()
        return ans
        