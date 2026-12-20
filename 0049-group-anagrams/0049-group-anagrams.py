class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        
        groups = {} 
#we'll be using sorted() here not .sort()
#dictionary key usage

        for word in strs:
            key = "".join(sorted(word))

            if key not in groups:
                groups[key] = []

            groups[key].append(word) #if same key, then add to groups{} with their respective key!

        return list(groups.values())

        