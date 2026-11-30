class Solution:
    def corpFlightBookings(self, bookings: list[list[int]], n: int) -> list[int]:

        ans = [0] * n 
        for f, l , s in bookings:
            ans[f - 1] += s
            if l < n:
                ans[l] -= s
        
        for i in range(1, n):
            ans[i] += ans[i - 1]
        
        return ans