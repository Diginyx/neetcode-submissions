class Solution:

    def exclusivePrefixProduct(self, nums: List[int]):
        prefix_array = [0]*len(nums)
        for i in range(len(nums)):
            if i == 0:
                prefix_array[i] = 1
            else:
                prefix_array[i] = prefix_array[i-1] * nums[i-1]
        
        return prefix_array

    def exclusiveSuffixProduct(self, nums: List[int]):
        suffix_array = [0]*len(nums)
        for i in range(len(nums)-1, -1, -1):
            if i == len(nums)-1:
                suffix_array[i] = 1
            else:
                suffix_array[i] = suffix_array[i+1] * nums[i+1]
        
        return suffix_array

    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefixArray = self.exclusivePrefixProduct(nums)
        suffixArray = self.exclusiveSuffixProduct(nums)
        result = []

        for i in range(len(nums)):
            result.append(prefixArray[i] * suffixArray[i])

        return result