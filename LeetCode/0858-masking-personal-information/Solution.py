class Solution:
    def maskPII(self, s: str) -> str:
        if '@' in s:

            arr = []

            for i in s:
                arr.append(i.lower())
            
            new = "".join(arr)

            code = new.split('@')
            code[0] = code[0][0] + "*****" + code[0][-1]

            return  "@".join(code)
        
        arr = []

        for i in s:
            if '0' <= i <= '9':
                arr.append(i)
        
        
        ans = "***-***-" + "".join(arr[len(arr)-4:len(arr)])
        
        n = len(arr)

        if n == 10:
            return ans

        elif n == 11:
            
            return "+*-"+ ans
        
        elif n == 12:

            return "+**-" + ans
        
        elif n == 13:

            return "+***-"+ans 
        
    

            