class Solution:

    def encode(self, strs: List[str]) -> str:
        s = ''
        for word in strs:
            s += str(len(word)) + '#' + word

        return s

    def decode(self, s: str) -> List[str]:
        result = [] 

        i=0
        while i < len(s):
            start=i

            while s[i] != '#':
                i+=1
            
            length = int(s[start:i])
            i+=1

            word = s[i:i+length]
            result.append(word)
            i += length

        return result

