class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        hashmap = {}
        for i in range(0,len(arr)):
            if arr[i] not in hashmap:
                hashmap[arr[i]]=1
            else:
                hashmap[arr[i]]=hashmap[arr[i]]+1
        dist=[]
        for key,val in hashmap.items():
            if val==1:
                dist.append(key)
        if k>len(dist):
            return ""
        else:
            return dist[k-1]



