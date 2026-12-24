class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean_string = ""

        for ch in s:
            if ch.isalnum():
                clean_string += ch
        
        l = 0
        r = len(clean_string) - 1
        clean_string = clean_string.lower()
        print(clean_string)

        while l <= r:
            if clean_string[l] != clean_string[r]:
                return False
            l += 1
            r -= 1
        
        return True