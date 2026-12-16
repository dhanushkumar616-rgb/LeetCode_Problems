class MyQueue:

    def __init__(self):
        self.in_stack = []   # Holds newly pushed elements
        self.out_stack = []  # Holds elements in FIFO order ready to pop/peek

    def push(self, x: int) -> None:
        # Simply push onto in_stack in O(1) time
        self.in_stack.append(x)

    def pop(self) -> int:
        # Ensure out_stack has the oldest element on top, then pop it
        self._move_if_needed()
        return self.out_stack.pop()

    def peek(self) -> int:
        # Ensure out_stack has the oldest element on top, then look at it
        self._move_if_needed()
        return self.out_stack[-1]

    def empty(self) -> bool:
        return len(self.in_stack) == 0 and len(self.out_stack) == 0

    def _move_if_needed(self) -> None:
        # Only transfer when out_stack is completely empty
        if len(self.out_stack) == 0:
            while len(self.in_stack) > 0:
                self.out_stack.append(self.in_stack.pop())