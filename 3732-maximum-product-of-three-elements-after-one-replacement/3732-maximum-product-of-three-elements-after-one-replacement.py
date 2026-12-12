class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        temp=nums
        m1,m2=0,0
        for i in temp:
            x=abs(i)
            if x>m1:
                m2=m1
                m1=x
            elif x>m2:
                m2=x
        return m1*m2*(100000)
        