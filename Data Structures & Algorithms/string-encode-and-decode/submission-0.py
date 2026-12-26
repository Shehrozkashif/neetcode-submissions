class Solution:

    def encode(self, strs: List[str]) -> str:
        encoding = ""
        for s in strs:
            encoding += str(len(s)) + "#" + s
        return encoding 


    def decode(self, s: str) -> List[str]:
        decoded = []
        i = 0
        while i < len(s):
            j = s.index("#",i)
            length = s[i :j]
            start = j + 1
            end = int(length) + start 
            dec = s[start:end]
            decoded.append(dec)
            i = end
        return decoded


