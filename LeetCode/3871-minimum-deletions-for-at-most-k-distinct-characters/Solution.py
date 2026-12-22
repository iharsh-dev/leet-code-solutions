class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = Counter(s)
        sort_freq = dict(sorted(freq.items(), key = lambda x : x[1]))
        if k >= len(sort_freq):
            return 0 
        
        ans = 0
        num = len(sort_freq) - k
        for key in sort_freq:
            ans+=sort_freq[key]
            num-=1
            if not num:
                break

        return ans