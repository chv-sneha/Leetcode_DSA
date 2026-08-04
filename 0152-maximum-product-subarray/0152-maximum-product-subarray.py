class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        # Brute Force
        # maxi = nums[0]
        # n = len(nums)

        # for i in range(n):
        #     prod = 1
        #     for j in range(i, n):
        #         prod = prod * nums[j]
        #         maxi = max(maxi, prod)
        # return maxi

        # Optimal Solution
        max_curr = nums[0]
        min_curr = nums[0]
        ans = nums[0]

        for num in nums[1:]:
            if num < 0:
                max_curr, min_curr = min_curr, max_curr

            max_curr = max(num, num * max_curr)
            min_curr = min(num, num * min_curr)
            ans = max(ans, max_curr)
        return ans

        

