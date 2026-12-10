class Solution {
public:
    vector<int> arrayChange(vector<int>& nums, vector<vector<int>>& operations) {
        unordered_map<int,int> map;
        for(int i=0;i<nums.size();i++){
            map[nums[i]]=i;
        }
        for(auto i:operations){
            int a=i[0];
            int b=i[1];
            int ind=map[a];
            nums[ind]=b;
            map[b]=ind;
        }
        return nums;
    }
};