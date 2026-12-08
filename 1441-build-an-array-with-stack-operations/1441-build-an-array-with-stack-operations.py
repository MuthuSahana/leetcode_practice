class Solution(object):
    def buildArray(self, target, n):
        """
        :type target: List[int]
        :type n: int
        :rtype: List[str]
        """
        l1=[]
        for i in range(1,n+1):
                l1.append("Push")
                if i not in target:
                    l1.append("Pop")
                if i==target[-1]:
                    break
        return l1
        