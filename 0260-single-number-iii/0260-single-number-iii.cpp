class Solution {
public:
    vector<int> singleNumber(vector<int>& nums) {
        unordered_map<int,int> map;
        for(int i:nums){
            map[i]++;
        }
        vector<int> ans;
        for(int i:nums){
            if(map[i]==1){
                ans.push_back(i);
            }
        }
        return ans;

    }
};