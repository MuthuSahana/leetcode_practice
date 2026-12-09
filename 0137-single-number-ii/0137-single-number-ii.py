class Solution(object):
    def singleNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        mp=Counter(nums)
        for i in mp:
            if mp[i]==1:
                return i