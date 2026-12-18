class Solution:
    def romanToInt(self, s: str) -> int:
        map={"I":1,"X": 10,"V":5,"L":50,"C":100,"D":500,"M":1000}
        total=0
        for i in range(len(s)):
            current=map[s[i]]
            if (i+1<len(s) and current<map[s[i+1]]):
                total-=current

            else:
                total+=current
        return total
        