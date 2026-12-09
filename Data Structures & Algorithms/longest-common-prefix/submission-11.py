class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        out=""
        index=0
        
        for z in range(len(strs[0])):
            for i in range(1,len(strs)):
                if index>=len(strs[i]) or strs[i][index]!=strs[0][index]:
                    return out
            out+=strs[0][index]
            index+=1
        return out