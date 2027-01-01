class Solution:
    def maxProfit(self, nums: List[int]) -> int:
        s=set()
        d=0
        m=float("-inf")
        me=nums[0]
        for i in range(len(nums)):
            if nums[i]<me:
                me=nums[i]
            d=max(d,nums[i]-me)
        return d

        