class Solution(object):
    def singleNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        mp=Counter(nums)
        ans=[]
        for i in mp:
            if mp[i]==1:
                ans.append(i)
        return ans