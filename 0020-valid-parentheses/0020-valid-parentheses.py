class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        """
        define stack
        check each char in stack:
            if ch == ({[
                then push 
            else:
                check empty:
                   false
            top = pop

            if ch == [ and top != ]:
                false
            if ch == { and top != }:
                false
            if ch == ( and top != ):
                false
        return len(stack) == 0
        """
        # stack = []
        # for ch in s:
        #     if ch == '(' or ch == '{' or ch == '[':
        #         stack.append(ch)
        #     else:
        #         if not stack:
        #             return False
        #         top = stack.pop()

        #         if ch == ')' and top != '(':
        #             return False
        #         if ch == '}' and top != '{':
        #             return False
        #         if ch == ']' and top != '[':
        #             return False
        
        # return len(stack) == 0

        stack = []

        pairs = {
            ')': '(',
            '}': '{',
            ']': '['
        }

        for ch in s:
            if ch in '([{':
                stack.append(ch)

            else:
                if not stack:
                    return False

                top = stack.pop()

                if pairs[ch] != top:
                    return False

        return len(stack) == 0


    

        



      