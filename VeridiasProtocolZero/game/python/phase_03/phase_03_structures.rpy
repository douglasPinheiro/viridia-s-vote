init python:

    class Phase03Queue:

        def __init__(self):
            self.items = []

        def enqueue(self, item):
            self.items.append(item)

        def dequeue(self):
            if self.is_empty():
                return None

            return self.items.pop(0)

        def peek(self):
            if self.is_empty():
                return None

            return self.items[0]

        def is_empty(self):
            return len(self.items) == 0

        def clear(self):
            self.items = []

        def to_list(self):
            return list(self.items)

        def size(self):
            return len(self.items)


    class Phase03Stack:

        def __init__(self):
            self.items = []

        def push(self, item):
            self.items.append(item)

        def pop(self):
            if self.is_empty():
                return None

            return self.items.pop()

        def peek(self):
            if self.is_empty():
                return None

            return self.items[-1]

        def is_empty(self):
            return len(self.items) == 0

        def clear(self):
            self.items = []

        def to_list(self):
            return list(self.items)

        def size(self):
            return len(self.items)