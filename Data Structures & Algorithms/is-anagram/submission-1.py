class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        data1 = {}
        data2 = {}

        for c in s:
            if c in data1:
                data1[c]+=1
            else:
                data1[c] = 1

        for c in t:
            if c in data2:
                data2[c]+=1
            else:
                data2[c] = 1

        if len(data1) != len(data2):
            return False

        for i in data1:
            if data1[i] != data2.get(i, 0):
                return False
        
        return True
            
        