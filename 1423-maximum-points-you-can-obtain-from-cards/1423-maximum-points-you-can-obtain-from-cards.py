class Solution:
    def maxScore(self, cardPoints: List[int], k: int) -> int:
        
        n = len(cardPoints)
        left = 0
        total , sliding_sum = sum(cardPoints), sum(cardPoints[0: n - k])
        curr = total - sliding_sum
        ans = curr

        for right in range(n - k , n):
            sliding_sum += cardPoints[right] - cardPoints[left]
            curr = curr - cardPoints[right] + cardPoints[left]
            ans = max(ans, curr )
            left += 1
        
        return ans

