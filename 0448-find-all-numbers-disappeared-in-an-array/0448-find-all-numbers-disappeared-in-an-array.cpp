class Solution {
public:
    vector<int> findDisappearedNumbers(vector<int>& nums) {
        set<int> s(nums.begin(),nums.end());
        vector<int> num1;
        for(int i=1;i<=nums.size();i++){
            if(s.find(i)==s.end()){
                num1.push_back(i);
            }
        }
        return num1;
    }
};