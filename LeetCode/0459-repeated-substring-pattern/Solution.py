class Solution:
    def repeatedSubstringPattern(self, s: str) -> bool:
        n = len(s)
        for i in range(1,n):
            if n % i == 0:
                
                if s == s[0:i]*(n//i):
                    return True
        
        return False
