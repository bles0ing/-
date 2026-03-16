class Solution(object):
    def minDeletion(self, s, k):
        dic={}
        res=0
        for i in s:
            dic[i]=s.count(i)
        cnt=len(list(dic.keys()))
        cnt=cnt-k
        list1=list(dic.values())
        list1.sort()
        if cnt<=0:#如果要求保留超出题目则返回0
            return 0
            
        for i in list1[:cnt]:
                    res+=i
        return res
        
            
        
