class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        jj = {}
        for num in nums:
            jj[num] = jj.get(num,0)+1

        rr = []
        for kk,v in jj.items():
            rr.append([v,kk]) 


        rr.sort()

        result =[]

        while k>0:
            c = rr.pop()
            result.append(c[1])
            k-=1
        
        return result