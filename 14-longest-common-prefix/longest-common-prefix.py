class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        string1=strs[0]
        for i,c in enumerate(string1):
            for j in range(1,len(strs)):
                string2=strs[j]
                if(i>=len(strs[j]) or c!=string2[i]):
                    return string1[:i]
        return strs[0]