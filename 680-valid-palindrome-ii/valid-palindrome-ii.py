class Solution(object):
    def validPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """

        def is_Palindrome(str ,l, r):
            while l<r:
                if (str[l] != str[r]):
                    return False
                else:
                    l += 1
                    r -= 1
            return True

        l = 0
        r = len(s) -1
        while l<r:
            if (s[l] != s[r]):
                if is_Palindrome(s, l, r-1) or is_Palindrome(s, l+1, r):
                    return True
                else:
                    return False
            
            else:
                l += 1
                r -= 1
        
        return True






        
