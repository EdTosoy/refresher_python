# queue = first in, first out
from collections import deque

queue = deque(["task 1", "task 2", "task 3"])

queue.append("task 4")
print(queue.popleft())  # task 1
print(queue.pop())  # task 4
