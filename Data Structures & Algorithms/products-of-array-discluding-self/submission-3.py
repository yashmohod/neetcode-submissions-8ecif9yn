class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        zz = 0 
        p = 1
        n = len(nums) 
        for i in range(n):
            zz += 1 if nums[i] == 0 else 0
            if zz >=2:
                return [0]*n

            p = p*nums[i] if nums[i]!=0 else p
        res = []
        for i in range(n):
            
            if nums[i] == 0 :
                a = [0]*n
                a[i] = p
                return a
            
            res.append(p//nums[i])
        
        return res