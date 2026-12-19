class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        hashmap = dict()

        for char in s:
            if hashmap.get(char) is None:
                hashmap[char] = 1
            else:
                hashmap[char] += 1

        for char in t:
            if hashmap.get(char) is not None:
                hashmap[char] -= 1
            else:
                return False
        
        for key, value in hashmap.items():
            if value != 0:
                return False

        return True
        