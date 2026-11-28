class Solution:
    def reverseVowels(self, s: str) -> str:
        n = len(s)
        s = list(s)
        vowels = 'aeiouAEIOU'
        left = 0
        right = n - 1
        while left < right:
            if s[left] in vowels and s[right] in vowels:
                s[left],s[right] = s[right],s[left]
                left += 1
                right -= 1
            elif s[right] not in vowels:    
                right -= 1
            elif s[left] not in vowels:
                left += 1  
        return ''.join(s)      

