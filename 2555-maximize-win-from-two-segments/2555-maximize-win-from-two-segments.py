class Solution:
    def maximizeWin(self, prizePositions: list[int], k: int) -> int:
        
        n = len(prizePositions)
        left, curr = 0 , 0
        ans = 0

        dp = [0] * (n + 1)
        for right in range(n):
            curr += 1
            while prizePositions[right] - prizePositions[left] > k:
                left += 1
                curr -= 1
            
            ans = max(ans, dp[left] + curr)
            dp[right + 1] = max(dp[right] , curr)
        
        return ans
