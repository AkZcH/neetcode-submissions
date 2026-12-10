class Solution:
    def isPalindrome(self, s: str) -> bool:
        original = ''.join(c.lower() for c in s if c.isalnum())
        reversed = original[::-1]

        return original == reversed
