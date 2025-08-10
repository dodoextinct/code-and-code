class Solution:
    def three_sum(arr, target=0):
        arr.sort()
        
        ans = []
        
        for i in range(0, len(arr)-2):
            if i> 0 and arr[i] == arr[i-1]:
                continue
            l = i+1
            r = len(arr)-1
            
            while l < r:
                s = arr[i]+arr[l]+arr[r]
                if s == target:
                    ans.append([arr[i], arr[l], arr[r]])
                    l+=1
                    r-=1
                    while l < r and arr[l] == arr[l-1]:
                        l+=1
                    while l < r and arr[r] == arr[r+1]:
                        r-=1
                elif s < 0:
                    l+=1
                else:
                    r-=1
        return ans