class Solution {
    public int maxProfit(int[] prices) {
        int low=Integer.MAX_VALUE;
        int best=0;
        for(int p:prices){
            best=Math.max(best,p-low);
            low=Math.min(low,p);
        }
        return best;
    }
}