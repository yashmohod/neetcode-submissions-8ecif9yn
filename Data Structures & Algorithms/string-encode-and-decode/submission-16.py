class Solution:

    def encode(self, strs: List[str]) -> str:
        
        res = ""
        for i in strs:
            l = str(len(i))
            res += l+"#"+i

        return res

    def decode(self, s: str) -> List[str]:

        n = ""
        res = []
        i = 0
        while i < len(s):

            while s[i] != "#":
                n+= s[i]
                i+=1
            n = int(n)
            res.append(s[i+1:i+n+1])
            i = i+n +1
            n = ""
            
        
        return res
        