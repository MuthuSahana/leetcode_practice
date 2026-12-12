class Solution {
    public long maxProduct(int[] nums) {
        int[] temp=nums;
        int m1=0;
        int m2=0;
        for(int i=0;i<nums.length;i++){
            int x=Math.abs(temp[i]);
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
}