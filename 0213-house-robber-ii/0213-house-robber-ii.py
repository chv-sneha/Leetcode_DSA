class Solution(object):
    def rob(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        if len(nums) == 1:
            return nums[0]
        
        case1 = self.helper(nums[1:])
        case2 = self.helper(nums[:-1])
        return max(case1, case2)

    def helper(self, nums):
        rob1 = 0
        rob2 = 0
        for num in nums:
            newRob = max(rob1 + num, rob2)
            rob1 = rob2
            rob2 = newRob
        return rob2
                