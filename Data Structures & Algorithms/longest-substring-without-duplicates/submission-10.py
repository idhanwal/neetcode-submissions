class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        charset = set()

        l = 0
        res = 0
        for r, ch in enumerate(s):
            
            while ch in charset:
                charset.remove(s[l])
                l += 1
            charset.add(ch)
            res = max(res, len(charset))
        
        return res

