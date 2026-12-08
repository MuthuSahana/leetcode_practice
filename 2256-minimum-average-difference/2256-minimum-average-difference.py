class Solution(object):
    def minimumAverageDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        total=sum(nums)
        left=0
        minimum=float('inf')
        ans=0
        n=len(nums)
        for i in range(n):
            left+=nums[i]
            right=total-left
            avg1=left//(i+1)
            avg2=0
            if i!=n-1:
                avg2=right//(n-i-1)
            diff=abs(avg1-avg2)
            if diff<minimum:
                minimum=diff
                ans=i
        return ans
        