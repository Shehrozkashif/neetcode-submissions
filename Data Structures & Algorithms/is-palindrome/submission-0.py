class Solution:
    def isPalindrome(self, s: str) -> bool:
        rev = s[::-1]
        rev = rev.lower()
        s = s.lower()
        rev = ''.join(filter(str.isalnum, rev))
        s = ''.join(filter(str.isalnum, s))
        
        
        if s == rev:
            return True
        else:
            return False    
        