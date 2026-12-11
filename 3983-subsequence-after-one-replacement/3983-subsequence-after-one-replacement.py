class Solution(object):
    def canMakeSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        n=len(s)
        a,b=0,0
        for c in t:
            if b<n and c==s[b]:
                b+=1
            b=max(b,a+1)
            if b==n:
                return True
            if a<n and c==s[a]:
                a+=1
            if a==n:
                return True
        return False