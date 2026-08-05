import heapq

class Solution(object):
    def findKthLargest(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        # return nums[k+1] 
        '''
        1) Min Heap
        2) Quick selection

        1) Min heap:
        create min heap
        for each elem
            insert into heap : heapqueue is priority queue
        if heap size > k
            pop min elem

        '''
        min_heap = []
        for num in nums:
            heapq.heappush(min_heap, num)
            if len(min_heap) > k:
                heapq.heappop(min_heap)
        return min_heap[0]
            

        