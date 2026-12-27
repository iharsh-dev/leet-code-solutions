class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        while t:
            if x < 70 and t >= fastRate:
                t-=fastRate
                x += 1
            elif x >= 70 and t >= slowRate:
                t-=slowRate
                x+= 1
            else:
                break

        return min(100,x)
        