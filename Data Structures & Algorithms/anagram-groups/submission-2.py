class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        a={}
        for word in strs:
            
            letters = list(word)
            letters.sort()
            sorted_word = "".join(letters)
            if sorted_word in a:
                a[sorted_word].append(word)
            else:
                a[sorted_word] =[word]
        return list(a.values())