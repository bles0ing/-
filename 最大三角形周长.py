class Solution(object):
    def largestPerimeter(self, nums):
        x,i,j=-1,0,1
        q=sorted(nums,reverse=True)
        def check(a,b,c):
            a+=1
            b+=1
            c+=1
            if c<len(nums):
                if q[a]>=q[b]+q[c]:
                    return check(a,b,c)
                elif q[a]<q[b]+q[c]:
                    return q[a]+q[b]+q[c]
            else:
                return 0
        return check(x,i,j)
