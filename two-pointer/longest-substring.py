class Soln:
    def longestSubstring(self, s):
        
        n = len(s)
        l = r = 0
        
        seen = set()
        ans = 0
        
        while r != n:
            if s[r] in seen:
                while s[r] in seen:
                    seen.remove(s[l])
                    l+=1
            else:
                seen.add(s[r])
            r+=1
            ans = max(ans, r-l+1)
        return ans