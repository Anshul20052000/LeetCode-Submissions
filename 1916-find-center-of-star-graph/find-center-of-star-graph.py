class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        # dt = {}
        # for ele in edges:
        #     dt[ele[0]] = dt.get(ele[0], 0) + 1
        #     dt[ele[1]] = dt.get(ele[1], 0) + 1
        # for k, v in dt.items():
        #     if v == len(edges):
        #         return k
        first_edge, second_edge=edges[0],edges[1]
        return first_edge[0] if first_edge[0] in second_edge else first_edge[1]
        

        