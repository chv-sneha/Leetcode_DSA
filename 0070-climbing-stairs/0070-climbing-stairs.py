class Solution(object):
    def climbStairs(self, n):
        """
        :type n: int
        :rtype: int
        """

        # one = 1
        # two = 1

        # for i in range(n - 1):
        #     temp = one
        #     one = one + two
        #     two = temp
        
        # return one

        dp = [0] * ( n + 1 )
        dp[n] = 1
        dp[n - 1] = 1

        for i in range(n - 2, -1, -1):
            dp[i] = dp[i + 1] + dp[i + 2]
        return dp[0]
            

        