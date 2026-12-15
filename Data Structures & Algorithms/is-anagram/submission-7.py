class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        ss = Counter(s)
        tt = Counter(t)

        for k,v in ss.items():
            if k not in tt:
                return False
            if tt[k] != v:
                return False
        for k,v in tt.items():
            if k not in ss:
                return False
            if ss[k] != v:
                return False
        return True 