class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        minimum = 99999
        if len(strs) == 0: 
            return ""
        for rec1 in strs:
            if len(rec1) < minimum:
                minimum = len(rec1)
        
        rec = ""
        for i in range(0,minimum):
            slovo = strs[0][i]
            for rec1 in strs:
                if rec1[i] != slovo:
                    return strs[0][0:i]
            rec+=slovo
        return rec
        
        