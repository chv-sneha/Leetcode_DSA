class Solution(object):
    def canPartition(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        total = sum(nums)
        dp = [False] * (total + 1)
        if total % 2 != 0 :
            return False

        dp[0] = True
        
        target = total // 2

        for num in nums:
            for i in range(target, num - 1, -1):
                dp[i] = dp[i] or dp[i - num]
        return dp[target]
        