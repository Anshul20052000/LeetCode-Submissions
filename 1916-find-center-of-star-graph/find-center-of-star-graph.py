class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        dt = {}
        for ele in edges:
            dt[ele[0]] = dt.get(ele[0], 0) + 1
            dt[ele[1]] = dt.get(ele[1], 0) + 1
        for k, v in dt.items():
            if v == len(edges):
                return k
        

        