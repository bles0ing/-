class Solution(object):
    def maxCoins(self, piles):
        sum=0
        p=sorted(piles,reverse=True)
        cnt=len(p)//3
        for i in range(1,len(p)-cnt+1,2):
            sum+=p[i]
        return sum
