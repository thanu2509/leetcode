class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        xorr=0
        for i in range(0,len(nums)+1):
            xorr= xorr ^ i
        for i in nums:
            xorr=xorr^i
        return xorr

        