class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1]*26
        res = 0
        n = len(s)
        for i in range(n):
            ch = ord(s[i]) - 97
            leftStart = i - last[ch]
            rightEnd = n - i
            res += leftStart * rightEnd
            last[ch] = i
        return res