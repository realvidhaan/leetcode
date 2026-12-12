class Solution:
    def addToArrayForm(self, num: List[int], k: int) -> List[int]:
        lst=[]
        sys.set_int_max_str_digits(10**5)
        for i in str(int("".join(map(str, num)))+k):
            lst.append(int(i))
        return lst