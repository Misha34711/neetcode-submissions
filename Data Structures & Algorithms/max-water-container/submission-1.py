class Solution:
    def maxArea(self, nums: List[int]) -> int:
        re=0
        i=0
        j=len(nums)-1
        while(i<j):
            re=max(re,(j-i)*min(nums[i],nums[j]))
            if nums[i]<nums[j]:
                i+=1
            else:
                j-=1
        return re

        