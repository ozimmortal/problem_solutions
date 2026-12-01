class Solution:
    def rob(self, nums: List[int]) -> int:
        
        if len(nums) <= 1: return max(nums)
        dp1, dp2 = nums[0] , nums[1]
        for i in range(2, len(nums)):
            acc = nums[i] + dp1
            dp1 , dp2 = max(dp1,dp2) , acc
        
        return max(dp1,dp2)

            
        