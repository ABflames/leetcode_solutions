class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        if len(s) != len(t):
            return False

        frequency = {}

        for char in s:
            if char in frequency:
                frequency[char] += 1
            else:
                frequency[char] = 1

        for char in t:
            if char not in frequency:
                return False
            if frequency[char] == 0:
                return False
            
            frequency[char] -= 1 #if a character has a frequency of 2 n v use it once, the remaining frequecny becomes 1.

        return True
            