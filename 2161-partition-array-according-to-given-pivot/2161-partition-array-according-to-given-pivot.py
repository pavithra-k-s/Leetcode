class Solution:
    def pivotArray(self, nums: list[int], pivot: int) -> list[int]:
        left=0
        right=len(nums)-1
        le=[]
        ri=[]
        eq=[]
        for i in range(len(nums)):
            if nums[i]>pivot:
                ri.append(nums[i])               
            elif nums[i]==pivot:
                eq.append(nums[i])
            else:
                le.append(nums[i])
        return  le+eq+ri    

                