from collections import defaultdict

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        dt = defaultdict(int)
        for ch in s:
            dt[ch] += 1
        dist_ch = len(dt.keys())
        ans = 0
        if dist_ch > k:
            # sorted_dt = dict(sorted(dt.items(), key = lambda item : item[1]))
            sorted_ls = list(sorted(dt.values()))
            # for key, val in sorted_dt.items():
            for val in sorted_ls:
                ans += val
                dist_ch -= 1
                if dist_ch == k:
                    return ans
        return ans