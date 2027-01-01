class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        l2=set()
        for i in nums:
            if i in l2:
                return True
            else:
                l2.add(i)
        return False