class Solution(object):
    def differenceOfSums(self, n, m):
        """
        :type n: int
        :type m: int
        :rtype: int
        """
        # num1 = []
        # num2 = []

        # for i in range(1, n + 1):
        #     if i % m == 0:
        #         num2.append(i)
        #     else:
        #         num1.append(i)

        # return sum(num1) - sum(num2)




        # Brute Force
        # num1 = 0
        # num2 = 0
        # for i in range(1, n+1):
        #     if i % m == 0:
        #         num2 += i
        #     else:
        #         num1 += i
        # return num1 - num2


        # Optimized
        total = n * ( n + 1) // 2
        k = n // m
        num2 = m * k * (k + 1) // 2
        num1 = total - num2
        return num1 - num2
 


            
      

        
        