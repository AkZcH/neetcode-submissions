class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        result = [1] * len(nums)

        i = 1
        product = 1
        while i < (len(nums)):
            product *= nums[i-1]
            result[i] *= product
            i+=1

        i-=1
        product = 1
        while i >= 0:
            result[i] *= product
            product *= nums[i]
            i-=1

        return result