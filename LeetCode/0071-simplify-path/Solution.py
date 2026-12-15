class Solution:
    def simplifyPath(self, path: str) -> str:
        ans = [path[0]]
        i = 1
        while i < len(path):
            if path[i] == '/':
                if ans[-1] != '/':
                    ans.append(path[0])
                i+=1
            elif path[i] == ".":
                count = 0
                j = i
                while j < len(path) and path[j] != "/":
                    if path[j] == ".":
                        count+=1
                    j+=1
                if count != j - i :
                    while i < len(path) and path[i] != '/':
                        ans.append(path[i])
                        i+=1
                else:
                    coun = j - i 
                    if coun == 1:
                        i = j
                    elif coun == 2:
                        if len(ans) > 1:
                            ans.pop()
                            while ans[-1] != "/":
                                ans.pop()
                        i = j
                    else:
                        while i < len(path) and path[i] != '/':
                            ans.append(path[i])
                            i+=1 
            else:
                while i < len(path) and path[i] != '/':
                    ans.append(path[i])
                    i+=1 
        if len(ans) > 1 and ans[-1] == '/':
            ans.pop()
        return "".join(ans)
                    
                    
