class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        """
        :type s: str
        :type sub: str
        :type mappings: List[List[str]]
        :rtype: bool
        """
        mp={}
        for a,b in mappings:
            if  a not in mp:
                mp[a]=set()
            mp[a].add(b)
        for i in range(len(s)-len(sub)+1):
            for j in range(len(sub)):
                if s[i+j]!=sub[j] and s[i+j] not in mp.get(sub[j],set()):
                    break
            else:
                    return True
        return False