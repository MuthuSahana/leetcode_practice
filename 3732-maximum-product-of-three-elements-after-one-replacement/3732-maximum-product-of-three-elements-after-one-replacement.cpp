class Solution {
public:
    long long maxProduct(vector<int>& nums) {
        int m1=0;
        int m2=0;
        for(int i=0;i<nums.size();i++){
            int x=abs(nums[i]);
            if(x>m1){
                m2=m1;
                m1=x;
            }
            else if(x>m2){
                m2=x;
            }
        }
        return (long)m1*m2*100000;
    }
};