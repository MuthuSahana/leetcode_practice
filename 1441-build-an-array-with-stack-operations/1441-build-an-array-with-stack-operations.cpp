class Solution {
public:
    vector<string> buildArray(vector<int>& target, int n) {
        vector<string> num1;
        for(int i=1;i<=n;i++){
            num1.push_back("Push");
            if(count(target.begin(),target.end(),i)==0){
                num1.push_back("Pop");
            }
            if(i==target.back()){
                break;
            }
        }
        return num1;
    }
};