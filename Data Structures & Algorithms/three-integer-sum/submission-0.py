class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []

        nums.sort()
        size = len(nums)

        for i in range(size - 2):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            left = i+1
            right = size - 1

            while left < right:

                total = nums[i] + nums[left] + nums[right]

                if(total == 0):
                    while(left < right and nums[left] == nums[left + 1]):
                        left += 1
                    while(left < right and nums[right] == nums[right - 1]):
                        right -= 1
                    entry = []
                    entry.append(nums[i])
                    entry.append(nums[left])
                    entry.append(nums[right])
                    result.append(entry)
                    left += 1
                    right -= 1
                
                elif total < 0 :
                    left += 1
                
                else:
                    right -= 1

        return result