class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group = {}
        for s in strs:
            str_list = [0]*26

            for char in s:
               pos = ord(char) - ord('a')
               str_list[pos] += 1
            
            k = tuple(str_list)

            if k not in group:
                group[k] = []
            
            group[k].append(s)
        return list(group.values())

            