class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        result = []
        data = {}

        for i, num in enumerate(nums):
            if target - num  in data:
                return [data[target - num], i]
    
            data[num] = i



