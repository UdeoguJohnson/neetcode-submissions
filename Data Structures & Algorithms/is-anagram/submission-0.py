class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        if len(s) != len(t):
            return False
        
        for i in range(len(s)):
            ch = s[i]

            if ch not in t:
                return False
            t = t.replace(ch, "", 1)

        if len(t) == 0:
            return True
        return False

                