class Solution:
    def isPalindrome(self, s: str) -> bool:
        trim_s = [c.lower() for c in s if c.isalnum()]
        i = 0
        j = len(trim_s)-1

        while i < j:
            if trim_s[i] != trim_s[j]:
                return False
            else:
                i += 1
                j -= 1
            
        return True