class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        
        ans, coll = 0 , defaultdict(int)
        coll[0] = 1
        curr = 0

        for num in nums:
            curr += num
            ans += coll[curr - k]
            coll[curr] += 1
        
        return ans