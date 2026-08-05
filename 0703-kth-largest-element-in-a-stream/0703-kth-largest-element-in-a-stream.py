import heapq
class KthLargest(object):
    def __init__(self, k, nums):
        """
        :type k: int
        :type nums: List[int]
        """
 
        self.k = k
        self.heap = nums

        heapq.heapify(self.heap)
        while len(self.heap) > k:
            heapq.heappop(self.heap)

    def add(self, val):
        """
        :type val: int
        :rtype: int
        """
        heapq.heappush(self.heap, val)

        if len(self.heap) > self.k:      # Importing from init
            heapq.heappop(self.heap)
    
        return self.heap[0]

# Your KthLargest object will be instantiated and called as such:
# obj = KthLargest(k, nums)
# param_1 = obj.add(val)
"""
1) Remember to add self , to access in another method
Init method:
    convert list to heap 
    check len > k:
        pop
    
Add method:
    push
    check if len(heap) > n:
        pop
return heap[0]
"""