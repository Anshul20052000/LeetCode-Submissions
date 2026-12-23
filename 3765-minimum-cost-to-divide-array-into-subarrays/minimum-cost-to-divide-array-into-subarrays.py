class Solution:
    n = 0
    memo = []

    def solve(self, l, k, prefixNums, prefixCost):
        if l == self.n:
            return 0

        if self.memo[l] != -1:
            return self.memo[l]

        best = math.inf
        costBeforeStart = 0
        if l > 0:
            costBeforeStart = prefixCost[l-1]
        remainingCostSum = prefixCost[self.n-1] - costBeforeStart

        for r in range(l, self.n):
            subarrayCostSum = prefixCost[r] - costBeforeStart
            currSubarrayCost = (prefixNums[r] * subarrayCostSum) + (k * remainingCostSum)
            best = min(best, currSubarrayCost + self.solve(r+1, k, prefixNums, prefixCost))
        
        self.memo[l] = best

        return best

    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        self.n = len(nums)
        self.memo = [-1] * (self.n + 1)

        prefixCost = [cost[0]]
        prefixNums = [nums[0]]

        for i in range(1,self.n):
            prefixNums.append(prefixNums[i-1] + nums[i])
            prefixCost.append(prefixCost[i-1] + cost[i])

        return self.solve(0, k, prefixNums, prefixCost)
        