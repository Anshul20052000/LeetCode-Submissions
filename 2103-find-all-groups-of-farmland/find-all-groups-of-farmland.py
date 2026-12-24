class Solution:
    m = n = 0
    r = c = -1
    operations = [[0,1], [0,-1], [1,0], [-1,0]]

    def bfs(self, land, i, j):
        que = []
        que.append([i, j])
        while(len(que) > 0):
            ele = que.pop()
            self.r = max(ele[0], self.r)
            self.c = max(ele[1], self.c)
            for op in self.operations:
                i_ = ele[0] + op[0]
                j_ = ele[1] + op[1] 
                if i_ >= 0 and j_ >= 0 and i_ < self.m and j_ < self.n and land[i_][j_] == 1:
                    land[i_][j_] = 0
                    que.append([i_, j_])

    def dfs(self, land, i, j):
        land[i][j] = 0
        self.r = max(i, self.r)
        self.c = max(j, self.c)
        for op in self.operations:
            i_ = i + op[0]
            j_ = j + op[1]
            if i_ >= 0 and j_ >= 0 and i_ < self.m and j_ < self.n and land[i_][j_] == 1:
                self.dfs(land, i_, j_)

    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        self.m = len(land)
        self.n = len(land[0])
        result = []

        for i in range(self.m):
            for j in range(self.n):
                if land[i][j] == 1:
                    self.r = self.c = -1
                    self.bfs(land, i, j)
                    result.append([i, j, self.r, self.c])
        return result