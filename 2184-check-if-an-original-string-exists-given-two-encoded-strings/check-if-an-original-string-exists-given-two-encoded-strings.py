class Solution:
    Memo = []

    def solve(self, i, j, diff, s1, s2):
        if i == len(s1) and j == len(s2):
            return diff == 0

        if self.Memo[i][j][diff + 999] != -1:
            return self.Memo[i][j][diff + 999]

        if i < len(s1) and  s1[i].isdigit():
            num = 0
            k = i
            while k < len(s1) and k < k+3 and s1[k].isdigit():
                num = num*10 + int(s1[k])
                if self.solve(k+1, j, diff + num, s1, s2):
                    self.Memo[i][j][diff + 999] = True
                    return True
                k += 1

        if j < len(s2) and s2[j].isdigit():
            num = 0
            k = j
            while k < len(s2) and k < k+3 and s2[k].isdigit():
                num = num*10 + int(s2[k])
                if self.solve(i, k+1, diff - num, s1, s2):
                    self.Memo[i][j][diff + 999] = True
                    return True
                k += 1

        # s2 should have more alphabets
        if diff > 0 and j < len(s2) and s2[j].isalpha(): 
            if self.solve(i, j+1, diff-1, s1, s2):
                self.Memo[i][j][diff + 999] = True
                return True

        # s1 should have more alphabets
        if diff < 0 and i < len(s1) and s1[i].isalpha():
            if self.solve(i+1, j, diff+1, s1, s2):
                self.Memo[i][j][diff + 999] = True
                return True

        if diff == 0 and i < len(s1) and j < len(s2) and s1[i] == s2[j]:
            if self.solve(i+1, j+1, diff, s1, s2):
                self.Memo[i][j][diff + 999] = True
                return True
            
        self.Memo[i][j][diff + 999] = False
        return False


    def possiblyEquals(self, s1: str, s2: str) -> bool:
        self.Memo = [[[-1]*1999 for _ in range(41)] for _ in range(41)]
        return self.solve(0, 0, 0, s1, s2)