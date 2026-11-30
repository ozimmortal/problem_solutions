class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        
        heap = []
        curr_cap = 0

        trips.sort(key= lambda x:x[1])
        n = len(trips)
        print(trips)
        for pas, s, e in trips:
            while heap and heap[0][0] <= s:
                curr_cap -= heapq.heappop(heap)[1]
            
            if curr_cap + pas > capacity:
                print(s, e)
                return False
            
            curr_cap += pas
            heapq.heappush(heap, [e , pas])
        
        return True

