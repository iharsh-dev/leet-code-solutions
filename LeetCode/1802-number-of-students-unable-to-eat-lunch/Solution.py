from collections import deque
class Solution:
    def countStudents(self, students: list[int], sandwiches: list[int]) -> int:
        n = len(students)
        take = 0
        que = deque(students)
        sandwiches.reverse()
        not_take = 0
        while True:
            food = sandwiches.pop()
            stud = que.popleft()
            if food != stud:
                not_take+=1
                que.append(stud)
                sandwiches.append(food)
            else:
                not_take = 0
                take += 1

            if take == n:
                return 0
            
            if not_take == len(que):
                return len(que)
        