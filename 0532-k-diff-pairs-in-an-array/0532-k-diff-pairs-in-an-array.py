class Solution(object):
    def findPairs(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        seen = set()
        pairs = set()

        for num in nums:
            if num - k in seen:
                pairs.add(num - k)
            if num + k in seen :
                pairs.add(num)
            seen.add(num)

        return len(pairs)

        