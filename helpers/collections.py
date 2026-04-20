class Queue:
    def __init__(self):
        self._list = []

    def enqueue(self, value):
        self._list.insert(0, value)

    def dequeue(self):
        return self._list.pop()

    def size(self):
        return len(self._list)


class Stack:
    def __init__(self):
        self._list = []

    def push(self, value):
        self._list.append(value)

    def pop(self):
        return self._list.pop()

    def size(self):
        return len(self._list)

