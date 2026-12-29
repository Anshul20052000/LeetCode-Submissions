class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        bulb_arr = [False]*101
        for bulb in bulbs:
            bulb_arr[bulb] = not bulb_arr[bulb]
        ans = []
        for b in range(1, 101):
            if bulb_arr[b]:
                ans.append(b)
        return ans
        