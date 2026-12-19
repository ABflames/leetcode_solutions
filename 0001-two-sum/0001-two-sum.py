class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

#brute force O(n^2) n O(1)
        #for i in range(len(nums)):  #nested loops usage
        #    for j in range(i+1,len(nums)):
        #        complement = target - nums[i]

        #        if complement == nums[j]:
        #            return [i,j]

#hash map i.e key-value pairs O(n)
    #efficient look up
        seen = {} #to store number we encountered along with its index

        for i in range(len(nums)):
            complement = target - nums[i]

            if complement in seen:
                return [seen[complement],i]

            if complement not in seen:
                seen[nums[i]] = i




        
