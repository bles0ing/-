from collections import Counter
class Solution(object):
    def minSetSize(self, arr):
        dic1=Counter(arr)
        sum_num=len(arr)
        temp=sum_num
        res=0
        nums=list(sorted(dic1.values(),reverse=True))
        for i in nums:
            temp=temp-i
            res+=1
            if temp<=sum_num//2:
                return res
