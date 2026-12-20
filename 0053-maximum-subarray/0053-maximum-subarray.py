class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        max_s=nums[0]
        c_sum=0
        for i in range(len(nums)):
            c_sum+=nums[i]
            if c_sum>max_s:
                max_s=c_sum
            if c_sum<0:
                c_sum=0
        return max_s




