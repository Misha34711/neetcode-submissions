class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        s={}
        for x in range(len(nums)):
            if target-nums[x] in s:
                return [s[target-nums[x]],x]
            s[nums[x]]=x
        