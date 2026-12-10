class Solution(object):
    def arrayChange(self, nums, operations):
        """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """
        mp={}
        for i in range(len(nums)):
            mp[nums[i]]=i
        for i,j in operations:
            ind=mp[i]
            nums[ind]=j
            mp[j]=ind
        return nums
        