class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        self.strs = strs
        lcp = []
        shortest = min(strs, key=len) 

        for j in range(len(shortest)):
            for i in range(len(strs)-1):
                if strs[i][j] != strs[i+1][j]:
                    return str("".join(lcp))
            lcp.append(shortest[j])
        return str("".join(lcp))