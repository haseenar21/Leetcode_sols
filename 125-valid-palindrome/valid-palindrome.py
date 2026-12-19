class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        def is_alphanumeric(char):
            char = ord(char)
            return (97<= char <=122) or (65 <= char <= 90) or (48 <= char <= 57)

        l = 0
        r = len(s) - 1

        while l<r:
            if not (is_alphanumeric(s[l])):
                l += 1
                continue

            if not (is_alphanumeric(s[r])):
                r -= 1
                continue

            if s[l].lower() == s[r].lower():
                l += 1
                r -= 1
            else:
                return False
        return True
                




































        # def is_alphanumeric(char):
        #     code = ord(char)
        #     return (code >= 48 and code <= 57) or (code >= 65 and code <= 90) or (code >= 97 and code <= 122)

        # n = len(s)
        # l = 0
        # r = n-1
        # while (l<r):
        #     if not (is_alphanumeric(s[l])):
        #         l += 1
        #         continue
            
        #     if not (is_alphanumeric(s[r])):
        #         r -= 1
        #         continue

        #     if(s[l].lower() != s[r].lower()):
        #          return False
        #     else:
        #         l += 1
        #         r -= 1
        # return True


            
        
