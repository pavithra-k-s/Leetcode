class Solution:
    def sortArrayByParity(self, nums: List[int]) -> List[int]:
        ans, res = [], []

        for i in nums:
            if i % 2 == 0:
                ans.append(i)
            else:
                res.append(i)

        return ans + res
                                                       