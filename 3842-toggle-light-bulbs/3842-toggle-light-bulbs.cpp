class Solution {
public:
    vector<int> toggleLightBulbs(vector<int>& bulbs) {
        set<int> s;
        for(int b:bulbs){
            if(s.count(b)) s.erase(b);
            else s.insert(b);
        }
        return vector<int>(s.begin(),s.end());
    }
};