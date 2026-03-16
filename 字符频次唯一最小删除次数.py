from collections import Counter
class Solution(object):
    def minDeletions(self, s):
        d=Counter(s)
        sum=0
        j=0
        num_list=list(d.values())
        num_list=sorted(num_list,reverse=True)
        temp=num_list
        for i in num_list[:len(num_list)-1]:
            while i in temp[j+1:]:
                if i==0 :
                    break
                sum+=1
                i-=1
            temp.append(i)
            j+=1
        return sum
            
