class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        # Kadane algorithm
        maxi = nums[0]
        curr = 0
        for num in nums:
            curr = curr + num
            maxi = max(curr, maxi)
            if curr < 0:
                curr = 0
        return maxi
    

        # Brute force approach :
        # n = len(nums)
        # maxi =  float('-inf') 

        # for i in range(n):
        #     for j in range(i,n):
        #         sum = 0
        #         for k in range(i,j+1):
        #             sum = sum + nums[k]
        #         maxi = max(sum,maxi)
            
        # return maxi

        # Optimal : 
        # n = len(nums)
        # maxi =  float('-inf')

        # for i in range(n):
        #     sum = 0
        #     for j in range(i,n):
        #         sum = sum + nums[j]
        #         maxi = max(sum,maxi)
        # return maxi



 
    
        
