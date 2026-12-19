class Solution:
    # 用長度加分隔字
    def encode(self, strs: List[str]) -> str:
        res = ''
        for s in strs:
            res += str(len(s)) + "#" + s
        return res


    def decode(self, s: str) -> List[str]:
        res = []
        i, j = 0, 0
        while j < len(s):
            if s[j] == '#':
                length = int(s[i:j])
                string = s[j+1:j+length+1]
                res.append(string)
                i = j + length + 1
                j = i
            else:
                j += 1

        return res
