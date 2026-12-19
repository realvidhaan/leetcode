class Solution:
    def countTriples(self, n: int) -> int:
        lst=[]
        counter =0
        for i in range(1, n+1):
            lst.append(i)
        for j in list(combinations(lst, 3)):
            if j[0]**2+j[1]**2==j[2]**2:
                counter+=1
        return counter*2