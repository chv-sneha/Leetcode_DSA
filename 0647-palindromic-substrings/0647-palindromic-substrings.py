class Solution(object):
    def countSubstrings(self, s):
        """
        :type s: str
        :rtype: int
        """
        n = len(s)
        ans = 0

        # Expand around a given center
        def expand(left, right):

            count = 0

            # Keep expanding while we have valid
            # matching characters
            while left >= 0 and right < n and s[left] == s[right]:
                count += 1

                left -= 1
                right += 1

            return count

        for i in range(n):

            # Odd length palindrome
            # Example: "aba"
            ans += expand(i, i)

            # Even length palindrome
            # Example: "abba"
            ans += expand(i, i + 1)

        return ans