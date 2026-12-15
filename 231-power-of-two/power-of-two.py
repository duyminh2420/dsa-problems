class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        #return true if it is power of two 
        if n == 0:
            return False 
        while n % 2 == 0:
            n /= 2
        return n == 1