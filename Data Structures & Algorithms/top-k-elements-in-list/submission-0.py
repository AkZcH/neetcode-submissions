class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        group = {}

        for num in nums:
            if num in group:
                group[num] += 1
            else:
                group[num] = 1

        sorted_nums = sorted(group, key=group.get, reverse=True)

        return sorted_nums[:k]