class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        total = set()
        bulbs = [1]*(min(n,3))
        seen = set()

        def dfs(bulb,press):
            if press == presses:
                total.add(tuple(bulb))
                return
            
            state = (tuple(bulb),press)
            if state in seen:
                return
            seen.add(state)
            for i in range(1,5):
                if i == 1:
                    new = bulb.copy()
                    for j in range(min(n,3)):
                        new[j]^=1
                    dfs(new,press + 1)
                elif i == 2:
                    new = bulb.copy()
                    for j in range(1,min(n,3),2):
                        new[j]^=1
                    dfs(new,press + 1)
                elif i == 3:
                    new = bulb.copy()
                    for j in range(0,min(n,3),2):
                        new[j]^=1
                    dfs(new,press + 1)
                elif i == 4:
                    new = bulb.copy()
                    for j in range(0,min(n,3),3):
                        new[j]^=1
                    dfs(new,press + 1)
        
        dfs(bulbs,0)
        return len(total)
