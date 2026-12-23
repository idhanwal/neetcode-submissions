class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        smap = Counter(s)
        tmap = Counter(t)

        for k, v in smap.items():
            if k not in tmap or tmap[k] != v:
                return False
            del tmap[k]
        
        return True if not tmap else False