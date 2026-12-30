from collections import defaultdict

class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        dt = defaultdict(int)
        for ele in arr:
            dt[ele] += 1
        tmp_k = 0
        for key, val in dt.items():
            if val == 1:
                tmp_k += 1
                if tmp_k == k:
                    return key 
        return ""  


        