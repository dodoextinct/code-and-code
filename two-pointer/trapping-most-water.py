class Solution:
    def trap(arr):
        
        n = len(arr)
        l = 0
        r = n - 1
        
        l_max = r_max = 0
        
        area = 0
        
        while l < r:
            if arr[l] < arr[r]:
                if arr[l] > l_max:
                    l_max = arr[l]
                else:
                    area += l_max - arr[l]
                l+=1
            else:
                if arr[r] > r_max:
                    r_max = arr[r]
                else:
                    area += r_max - arr[r]
                r-=1
        
        return area
                