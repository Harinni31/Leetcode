class Solution:
    def firstUniqChar(self, s: str) -> int:
        map={}
        for ch in s:
            map[ch]=map.get(ch,0)+1
        for key,value in map.items():
            if value==1:
                return s.find(key)
        return -1
            
        