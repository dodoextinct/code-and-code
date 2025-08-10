class Solution:
    def container_most_water(arr):
        n = len(arr)
        l = 0
        r = n-1
        
        area = 0
        
        while l < r:
            h = min(arr[l], arr[r])
            area = max(area, h*(r-l))
            
            if arr[l] > arr[r]:
                r-=1
            else:
                l+=1
                
        return area