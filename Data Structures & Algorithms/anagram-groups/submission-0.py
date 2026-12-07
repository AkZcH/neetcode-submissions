class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}

        for s in strs:               
            value = ''.join(sorted(s))
            if value in groups:
                groups[value].append(s)
            else:
                groups[value] = [s]

        return list(groups.values())


        
