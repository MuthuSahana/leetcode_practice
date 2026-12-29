class Solution {
public:
    int maxProfit(int n, vector<vector<int>>& edges, vector<int>& score) {
        int N=1<<n;
        vector<int> need(n,0);
        for(auto &e:edges){
            need[e[1]]|=(1<<e[0]);
        }
        vector<long long> dp(N,-1);
        dp[0]=0;
        for(int mask=0;mask<N;mask++){
            if(dp[mask]==-1) continue;
            int pos=__builtin_popcount(mask)+1;
            for(int i=0;i<n;i++){
                if(mask&(1<<i)) continue;
                if((mask&need[i])==need[i]){
                    int next=mask|(1<<i);
                    dp[next]=max(dp[next],dp[mask]+1LL*score[i]*pos);
                }
            }
        }
        return dp[N-1];
    }
};