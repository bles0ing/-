class Solution(object):
    def numRescueBoats(self, people, limit):
        people.sort(reverse=True)
        sum=0
        temp=people[:]
        while temp:
            current=temp.pop(0)
            cnt=limit-current
            if temp:
                if cnt>=temp[-1]:
                    sum+=1
                    mo_wei=temp.pop(-1)
                    continue
            sum+=1
        return sum
