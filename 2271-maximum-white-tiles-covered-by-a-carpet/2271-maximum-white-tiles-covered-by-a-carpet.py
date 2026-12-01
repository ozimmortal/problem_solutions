class Solution:
    def maximumWhiteTiles(self, tiles: list[list[int]], carpetLen: int) -> int:
        
        tiles.sort()
        starts = [tile[0] for tile in tiles ]
        
        prefix = [0]
        for i, (l , r) in enumerate(tiles):
            prefix.append(prefix[i] + (r - l + 1))
        
        ans = 0
        for i in range(len(starts)):
            end = starts[i] + carpetLen - 1
            j = bisect_right(starts, end) - 1

            covered = prefix[j + 1] - prefix[i]
            if end < tiles[j][1]:
                covered -= tiles[j][1] - end

            ans = max(ans, covered)
        
        return ans