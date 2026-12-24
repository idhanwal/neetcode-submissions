class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for s in strs:
            encoded_string += str(len(s)) + "#" + s
        return encoded_string

    def decode(self, s: str) -> List[str]:
        if not s:
            return []
        r = 0
        l = 0
        res = []
        while l < len(s):
            r = l
            size = ""
            while s[r] != "#":
                size += s[r]
                r += 1
            size = int(size)
            res.append(s[r + 1 : r + 1 + size])
            l = r + 1 + size
        
        return res

