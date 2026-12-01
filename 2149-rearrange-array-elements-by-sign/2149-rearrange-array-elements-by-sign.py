class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        ele=[0]*len(nums)
        pos=0
        neg=1
        for i in nums:
            if i>0:
                ele[pos]=i
                pos+=2
            else:
                i<0
                ele[neg]=i
                neg+=2
        return ele

                



        