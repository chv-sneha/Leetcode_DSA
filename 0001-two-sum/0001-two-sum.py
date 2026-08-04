# class Solution(object):
#     def twoSum(self, nums, target):
#         seen = {}
#         for i in range(len(nums)):
#             diff = target - nums[i]
#             if diff in seen:
#                 return [seen[diff], i]
#             else:
#                 seen[nums[i]] = i


# class Solution(object):
#     def twoSum(self, nums, target):

#         arr = []
#         for i in range(len(nums)):
#             arr.append((nums[i],i))

#         arr.sort()

#         left = 0
#         right = len(nums) - 1

#         while(left < right):
#             curr = arr[left][0] + arr[right][0]

#             if curr == target:
#                 return [arr[left][1],arr[right][1]]
#             elif curr < target:
#                 left = left + 1
#             else:
#                 right = right - 1
                
#         return -1

        
class Solution(object):
    def twoSum(self, nums, target):
        # mp = {}

        # for i in range (len(nums)):
        #     diff = target - nums[i]

        #     if diff in mp:
        #         return [mp[diff],i]
        #     else:
        #         mp[nums[i]] = i

        n = len(nums)
        for i in range(n):
            for j in range(i+1, n):
                if nums[i] + nums[j] == target and i != j:
                    return[i,j]
