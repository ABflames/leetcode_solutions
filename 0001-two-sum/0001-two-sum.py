class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

#brute force O(n^2) n O(1)
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                complement = target - nums[i]

                if complement == nums[j]:
                    return [i,j]

#hash map O(n)

        
