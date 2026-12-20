class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        
# O(n) for both time n space        
        #seen = set()

        #for num in nums: #gives us each element rather than its index
        #    if num in seen:
        #        return True
            
        #    seen.add(num)
        #return False

        unique_nums = set(nums) # one-line solution

        return len(nums) != len(set(nums))

