class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        for i in range(m):
            for j in range(n):
                if nums1[i]>nums2[j]:
                    nums1[i],nums2[j]=nums2[j],nums1[i]
        nums1[:m] = sorted(nums1[:m]) 
        nums2.sort()
        nums1[m:] = nums2 
        
        
        
        


            
        