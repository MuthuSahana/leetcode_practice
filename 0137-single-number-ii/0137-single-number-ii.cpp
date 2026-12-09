class Solution {
public:
    int singleNumber(vector<int>& nums) {
        unordered_map<int,int> map;
        for(int i:nums){
            map[i]++;
        }
        for(int i:nums){
            if(map[i]==1){
                return i;
            }
        }
        return 0;
    }
};