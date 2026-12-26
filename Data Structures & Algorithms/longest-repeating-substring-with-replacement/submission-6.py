class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        window = {}
        l = 0
        res = 0
        mostRepeatedCharCount = 0 
        for r in range(0, len(s)):
            window[s[r]] = 1 + window.get(s[r], 0)
            if window[s[r]] > mostRepeatedCharCount:
                mostRepeatedCharCount = window[s[r]]

            while r - l + 1 - mostRepeatedCharCount > k:
                window[s[l]] -= 1
                if window[s[l]] == 0:
                    del window[s[l]]
                l += 1
            res = max(res, r - l + 1)
        return res