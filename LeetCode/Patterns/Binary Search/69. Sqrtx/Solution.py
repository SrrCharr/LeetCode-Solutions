class Solution(object):
    def mySqrt(self, x):
        """
        :type x: int
        :rtype: int
        """
        i = 0
        if x < 2:
            return x
        while (i <= x):
            if (i * i == x) :
                return i
            if (i * i > x ):
                return i - 1
            i += 1
        
        
            