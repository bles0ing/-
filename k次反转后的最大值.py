class Solution(object):
    def largestSumAfterKNegations(self, nums, k):
        fu_list=[]
        zh_list=[]
        nums.sort()
        for i in nums:
            if i<0:
                fu_list.append(i)
            else:
                zh_list.append(i)
        if k<len(fu_list) and fu_list:
            for i in range(k):
                fu_list[i]=-fu_list[i]
            return sum(fu_list)+sum(zh_list)
        elif fu_list and k>=len(fu_list):
            for i in fu_list:
                zh_list.append(-i)
            zh_list.sort()
            cnt=k-len(fu_list)
            if zh_list[0]==0 or cnt%2==0:
                return sum(zh_list)
            else:
                return sum(zh_list)-2*zh_list[0]            
        else:
            if k%2==0:
                return sum(zh_list)
            else:
                return sum(zh_list)-2*zh_list[0]
