class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        i=0
        c=1
        for j in range(1,len(nums)):
            if nums[i]==nums[j]:
                c+=1
                if c<=2:
                    i+=1
                    nums[i]=nums[j]
            else:
                i+=1
                nums[i]=nums[j]
                c=1
        return i+1
        