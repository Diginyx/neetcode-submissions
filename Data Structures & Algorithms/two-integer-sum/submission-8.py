class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        complements = {}

        for idx in range(len(nums)):
            complement = target - nums[idx]
            if complement in complements:
                return sorted([idx, complements[complement]])
            else:
                complements[nums[idx]] = idx
            