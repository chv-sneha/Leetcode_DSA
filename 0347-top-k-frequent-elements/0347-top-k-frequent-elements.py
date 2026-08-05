class Solution(object):
    def topKFrequent(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        '''
        Approach : MinHeap + HashMap
        freq = {}
        get the count of all 
        heap = []
        for every num, count in freq:
            push to heap
        if len(heap) > k:
            pop from heap
        res = []
        for _ in range(k):
            res.append(pop[1])
        return res
        '''

        freq = {}
        for num in nums:
            freq[num] = freq.get(num, 0) + 1
        heap = []
        for num,count in freq.items():
            heapq.heappush(heap,(count,num))
            if len(heap) > k:
                heapq.heappop(heap)
        res = []
        for _ in range(k):
            res.append(heapq.heappop(heap)[1])
        return res
        