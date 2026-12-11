class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        self.s = s
        self.t = t

        return sorted(s) == sorted(t)