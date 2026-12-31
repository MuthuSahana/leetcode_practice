class Solution(object):
    def findCenter(self, edges):
        """
        :type edges: List[List[int]]
        :rtype: int
        """
        l=[]
        for i,j in edges:
            if i in l:
                return i
            elif j in l:
                return j
            else:
                l.append(i)
                l.append(j)
                