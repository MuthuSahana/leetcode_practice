class Solution(object):
    def shuffle(self, nums, n):
        """
        :type nums: List[int]
        :type n: int
        :rtype: List[int]
        """
        l=[]
        l1=nums[0:n]
        l2=nums[n::]
        for i in range(len(nums)/2):
            l.append(l1[i])
            l.append(l2[i])
        return l