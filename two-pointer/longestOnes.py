class Solution:
    def longestOnes(self, nums) -> int:
        
        n = len(nums)
        l = 0
        
        flipped = 0
        ans = 0
        
        for r in range(n):
            if nums[r] == 0:
                flipped+=1
            while flipped > k:
                if nums[l]==0:
                    flipped-=1
                l+=1

            ans = max(r-l+1, ans)

        return ans