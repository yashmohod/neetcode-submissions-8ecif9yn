class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        a={}

        s=0
        for i in range(len(nums)):
            
            d = target - nums[i]

            if d in a :
                return [a[d],i]
            a[nums[i]]=i

        return []    
