from collections import defaultdict

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = defaultdict(int)  # frequency of chars in current window
        l = 0
        maxf = 0                  # max frequency of any single char in the window
        best = 0

        for r in range(len(s)):
            # include s[r]
            count[s[r]] += 1
            # track the highest frequency seen in the current window
            maxf = max(maxf, count[s[r]])

            # if non-dominant chars > k, shrink from left
            while (r - l + 1) - maxf > k:
                count[s[l]] -= 1
                l += 1

            # update best window length
            best = max(best, r - l + 1)

        return best
