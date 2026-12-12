class Solution {
    // int f(int i,int[] nums,int[] dp){
    //     if(i==0) return nums[0];
    //     if(dp[i]!=-1) return dp[i];
    //     int notpick=0+f(i-1,nums,dp);
    //     int pick=nums[i];
    //     if(i>=2) pick+=f(i-2,nums,dp);
    //     return dp[i]= Math.max(pick,notpick);
    // }
    public int rob(int[] nums) {
        int n=nums.length;
        int[] dp=new int[n];
        dp[0]=nums[0];
        for(int i=1;i<n;i++){
            int notpick=0+dp[i-1];
            int pick=nums[i];
            if(i>=2) pick+=dp[i-2];
            dp[i]= Math.max(pick,notpick);
        }
        int ans=dp[n-1];
        return ans;
    }
}
