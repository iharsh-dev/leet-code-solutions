class MyQueue:

    def __init__(self):
        self.input_ = []
        self.output_ = []

    def push(self, x: int) -> None:
        self.input_.append(x)

    def pop(self) -> int:

        for _ in range(len(self.input_)):

            self.output_.append(self.input_.pop())

        num = self.output_.pop()

        for _ in range(len(self.output_)):

            self.input_.append(self.output_.pop())

        return num

    def peek(self) -> int:

        for _ in range(len(self.input_)):

            self.output_.append(self.input_.pop())

        num = self.output_[-1]

        for _ in range(len(self.output_)):

            self.input_.append(self.output_.pop())

        return num

    def empty(self) -> bool:
        if len(self.input_):
            return False
        
        return True


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()