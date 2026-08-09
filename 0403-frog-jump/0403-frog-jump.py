class Solution(object):
    def canCross(self, stones):
        """
        :type stones: List[int]
        :rtype: bool
        """

        '''
        set, map
        function : pos, jump 
        if last pos : True
        if in mp : return value 
        for k, k+1, k-1
        next pos 
        check if next pos in map 
        if yes : True 
        False 
        call starts from (0,0)
        '''

        # stone_set = set(stones)
        # memo = {}

        # def solve(pos, jump):
        #     if pos == stones[-1]:
        #         return True
            
        #     if (pos, jump) in memo:
        #         return memo[(pos, jump)]

        #     for next_jump in [jump - 1, jump, jump + 1]:
        #         if next_jump <= 0:
        #             continue 
                
        #         next_pos = pos + next_jump

        #         if next_pos in stone_set:
        #             if solve(next_pos, next_jump):
        #                 memo[(pos, jump)] = True 
        #                 return True
                
        #     memo[(pos, jump)] = False
        #     return False

        # return solve(0,0)

        if len(stones) < 2 or stones[1] != 1:
            return False

        dp = {}

        for stone in stones:
            dp[stone] = set()

        dp[1].add(1)

        for i in range(1, len(stones)):
            curr_stone = stones[i]
            for jump in dp[curr_stone]:
                    for next_jump in [jump - 1, jump, jump + 1]:
                        if next_jump <= 0:
                            continue
                        next_stone = curr_stone + next_jump
                        if next_stone in dp:
                            dp[next_stone].add(next_jump)
                
        return len(dp[stones[-1]]) > 0


                
                






        