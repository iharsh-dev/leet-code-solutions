class Solution:
    def licenseKeyFormatting(self, s: str, k: int) -> str:
        arr = "".join(s.split('-'))
        ans = []
        i = len(arr) - 1
        while i >= 0:
            a = ""
            for _ in range(k):
                a+=(arr[i].upper())
                i-=1
                if i < 0:
                    break
            ans.append(a)
        return ("-".join(ans))[::-1]

        