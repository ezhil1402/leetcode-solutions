class Solution {
    static int findParent(int node,int[] parent){
        if(parent[node]==node) return node;
        return parent[node]=findParent(parent[node],parent);
    }
    static void union(int u,int v,int[] rank,int[] parent){
        int pu=findParent(u,parent);
        int pv=findParent(v,parent);
        if(pu==pv) return;
        if(rank[pu]<rank[pv]){
            parent[pu]=pv;
        }
        else if(rank[pv]<rank[pu]){
            parent[pv]=pu;
        }
        else{
            parent[pv]=pu;
            rank[pu]++;
        }
    }
    public int makeConnected(int n, int[][] edges) {
        //dsu
        int[] parent=new int[n];
        int[] rank=new int[n];
        for(int i=0;i<n;i++){
            parent[i]=i;
        }
        int extra=0;
        for(int[] edge:edges){
            int pu=findParent(edge[0],parent);
            int pv=findParent(edge[1],parent);
            if(pu==pv){
                extra++;
            }
            else{
                union(pu,pv,rank,parent);
            }
        }
        int com=0;
        for(int i=0;i<n;i++){
            if(parent[i]==i) com++;
        }
        if(extra>=com-1) return com-1;
        return -1;
    }
}