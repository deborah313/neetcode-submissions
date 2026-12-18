class Solution:
    def isPalindrome(self, s: str) -> bool:
        # we want to make 2 pointers, one that starts at the beginning
        # one at the end, then they wanna move and see if they're equal

        start = 0
        end = len(s) - 1
        

        while (start < end):
            if s[end].isalnum() == False:
                end = end - 1
            elif s[start].isalnum()== False:
                start = start + 1
            elif s[end].lower() == s[start].lower():
                end = end - 1
                start = start + 1
            else: 
                return False
        return True   