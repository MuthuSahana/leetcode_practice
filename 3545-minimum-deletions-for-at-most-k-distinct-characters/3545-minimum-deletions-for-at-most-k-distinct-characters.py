class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        freq=sorted(Counter(s).values())
        return sum(freq[:max(0,len(freq)-k)])