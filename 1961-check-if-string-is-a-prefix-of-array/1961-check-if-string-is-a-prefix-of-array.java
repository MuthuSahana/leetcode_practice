class Solution {
    public boolean isPrefixString(String s, String[] words) {
        String ans="";
        for(String word:words){
            ans+=word;
            if(ans.equals(s)){
                return true;
            }
            if(ans.length()>s.length()){
                return false;
            }
        }
        return false;
    }
}