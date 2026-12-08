class Solution(object):
    def findErrorNums(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        l1=[]
        for i in nums:
            if nums.count(i)>1:
                l1.append(i)
                break
        for i in range(1,len(nums)+1):
            if i not in nums:
                l1.append(i)
                break
        return l1