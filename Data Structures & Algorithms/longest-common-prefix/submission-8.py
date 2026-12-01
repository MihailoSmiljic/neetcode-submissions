class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        # if len(strs) == 1:
        #     return strs[0]
        # rec = ""
        # last = strs[0][0]
        # i = 0
        # while True:
        #     for s in strs:
        #         if i < len(s) and last != s[i]:
        #             return rec
        #     rec += last
        #     i+=1
        #     if i < len(strs[0]):
        #         last = strs[0][i]
        # return rec
        minimum = 99999
        for rec1 in strs:
            if len(rec1) < minimum:
                minimum = len(rec1)
        
        rec = ""
        for i in range(0,minimum):
            slovo = strs[0][i]
            for rec1 in strs:
                if rec1[i] != slovo:
                    return rec
            rec+=slovo
        return rec
        
