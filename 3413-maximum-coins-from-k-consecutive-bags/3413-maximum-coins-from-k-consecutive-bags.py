class Solution:
    def maximumCoins(self, coins: List[List[int]], k: int) -> int:
        
        coins.sort()
        starts = [coin[0] for coin in coins]
        ends = [coin[1] for coin in coins]

        prefix= [0]
        for i , (l , r, c) in enumerate(coins):
            prefix.append(prefix[i] + (r - l + 1) * c)
        
        print(prefix, starts)
        ans = 0
        for i in range(len(starts)):
            end = starts[i] + k - 1
            j = bisect_right(starts, end) - 1

            covered_s = prefix[j + 1] - prefix[i]
            if end < coins[j][1]:
                covered_s -= (coins[j][1] - end) * coins[j][2]
            
            start = ends[i] - k + 1
            l = bisect_left(ends , start) 

            covered_e = prefix[i + 1] - prefix[l]
            if start > coins[l][0]:
                covered_e -= (start - coins[l][0]) * coins[l][2]

            ans = max(ans, covered_s, covered_e)
        
        return ans