class Solution(object):
    def subtractProductAndSum(self, n):
        """
        :type n: int
        :rtype: int
        """
        sod = 0
        pod = 1
        for i in range (len(str(n))):
            a = n % 10
            pod *= a 
            sod += a
            n = n/10

        return (pod - sod)
        