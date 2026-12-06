class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        if n == 0:
            return False
        temp_n = n
        while temp_n % 2 == 0:
            temp_n /= 2
        if temp_n != 1:
            return False
        else:
            return True