class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""
        tmap = Counter(t)
        need = len(tmap)

        have = 0

        window = defaultdict(int)

        l = 0
        res = ""
        resLen = len(s)
        for r in range(len(s)):
            ch = s[r]
            window[ch] += 1
            if ch in tmap and tmap[ch] == window[ch]:
                have += 1
            while have == need:
                if r - l + 1 <= resLen:
                    resLen = r - l + 1
                    res = s[l : r + 1]
                window[s[l]] -= 1
                if s[l] in tmap and tmap[s[l]] > window[s[l]]:
                    have -= 1
                if window[s[l]] == 0:
                    del window[s[l]]
                l += 1
        
        return res if res else ""