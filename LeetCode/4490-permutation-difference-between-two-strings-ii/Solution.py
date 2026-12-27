class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        ds = defaultdict(list)
        for i in range(len(s)):
            ds[s[i]].append(i)

        cost = 0
        let = {x: 0 for x in t}
        for i in range(len(t)):
            cost += abs(ds[t[i]][let[t[i]]] - i)
            let[t[i]] += 1

        return cost
            
            