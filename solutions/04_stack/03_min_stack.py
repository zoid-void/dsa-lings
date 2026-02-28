"""
Min Stack

Design a stack that supports push, pop, top, and retrieving the minimum
element in constant time.

Implement the MinStack class:
    - __init__()    → Initialize the stack.
    - push(val)     → Push val onto the stack.
    - pop()         → Remove the element on top of the stack.
    - top()         → Get the top element of the stack.
    - get_min()     → Retrieve the minimum element in the stack.

Examples:
    stack = MinStack()
    stack.push(-2); stack.push(0); stack.push(-3)
    stack.get_min()  # returns -3
    stack.pop()
    stack.top()      # returns 0
    stack.get_min()  # returns -2

Hints:
    - Maintain a second stack that tracks the current minimum.
    - Each time you push, also push the current min onto the min stack.
    - When you pop, also pop from the min stack.
"""


class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.min_stack or val <= self.min_stack[-1]:
            self.min_stack.append(val)
        else:
            self.min_stack.append(self.min_stack[-1])

    def pop(self) -> None:
        self.stack.pop()
        self.min_stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def get_min(self) -> int:
        return self.min_stack[-1]


def _run_tests():
    _pass = _fail = 0

    def _check(actual, expected, desc):
        nonlocal _pass, _fail
        if actual == expected:
            _pass += 1
        else:
            _fail += 1
            print(f"  FAIL: {desc}")
            print(f"    Expected: {expected}")
            print(f"    Got:      {actual}")

    # Test case 1
    s = MinStack()
    s.push(-2)
    s.push(0)
    s.push(-3)
    _check(s.get_min(), -3, "get_min after push -2, 0, -3")
    s.pop()
    _check(s.top(), 0, "top after pop")
    _check(s.get_min(), -2, "get_min after pop")

    # Test case 2
    s2 = MinStack()
    s2.push(1)
    s2.push(2)
    _check(s2.top(), 2, "top is 2")
    _check(s2.get_min(), 1, "get_min is 1")
    s2.pop()
    _check(s2.top(), 1, "top after pop is 1")
    _check(s2.get_min(), 1, "get_min after pop is 1")

    if _fail:
        print(f"\n  {_pass} passed, {_fail} failed")
        raise SystemExit(1)
    print(f"  ✅ All {_pass} tests passed!")


if __name__ == "__main__":
    _run_tests()
