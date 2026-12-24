class Solution:
    def repeatedStringMatch(self, a: str, b: str) -> int:
        new = a
        count = 1
        for _ in range(max(2*len(b)//len(a),4)):
            if b in new:
                return count
            new = new + a
            count+=1
        
        return -1