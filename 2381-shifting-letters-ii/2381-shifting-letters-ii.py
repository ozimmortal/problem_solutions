class Solution:
   
    def shiftingLetters(self, s: str, shifts: List[List[int]]) -> str:
        
        n = len(s)
        pref = [0] * n

        for st , e, d in shifts:
            if d:
                pref[st] += 1
                if e + 1 < n:
                    pref[e + 1] -= 1
            else:
                pref[st] -= 1
                if e + 1 < n:
                    pref[e + 1] += 1
        for i in range(1, n):
            pref[i] += pref[i - 1]
        
        ans = ""
        for i, ch in enumerate(s):
            asc = ord(ch) + pref[i]
            if asc < ord('a'):
                dif = (ord('a') - asc - 1) % 26
                asc = ord('z') - dif
            elif asc > ord('z'):
                dif = (asc - ord('z') - 1) % 26
                asc = ord('a') + dif
            ans += chr(asc)
        return ans