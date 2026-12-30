class Solution:
    def validPalindrome(self, s: str) -> bool:
        def isPalindrome(left,right):
            while left <= right:
                if s[left] != s[right]:
                    return False
                left += 1
                right -= 1
            return True        
        n = len(s)
        left = 0
        right = n - 1
        while left <= right:
            if s[left] == s[right]:
                left += 1
                right -= 1
            else:
                # Delete left character OR right character
                return (isPalindrome(left + 1, right) or
                        isPalindrome(left, right - 1))    
        return True    