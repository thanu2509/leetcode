class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        count1 = count2 = 0
        candidate1 = candidate2 = None

        for num in nums:
            if num == candidate1:
                count1 += 1
            elif num == candidate2:
                count2 += 1
            elif count1 == 0:
                candidate1 = num
                count1 = 1
            elif count2 == 0:
                candidate2 = num
                count2 = 1
            else:
                count1 -= 1
                count2 -= 1

        result = []

        for num in [candidate1, candidate2]:
            if candidate1 is not None and num == candidate1:
                if nums.count(num) > len(nums) // 3:
                    result.append(num)
            elif candidate2 is not None and num == candidate2:
                if nums.count(num) > len(nums) // 3:
                    result.append(num)

        return result
        