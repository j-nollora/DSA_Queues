from queue_adt import Queue

class ListQueue(Queue):
    def __init__(self, capacity=5):
        self._items = []
        self.capacity = capacity
        self.front = -1
        self.rear = -1

    def isFull(self) -> bool:
        return len(self._items) >= self.capacity

    def enqueue(self, item):
        if self.isFull():
            print(f"⚠️ Overflow Error: Cannot enqueue '{item}'.")
            return
        if self.isEmpty():
            self.front = 0
        self.rear += 1
        self._items.append(item)

    def dequeue(self):
        if self.isEmpty():
            raise IndexError("❌ Underflow Error: Dequeue from an empty queue")
        value = self._items.pop(0)
        if len(self._items) == 0:
            self.front = -1
            self.rear = -1
        else:
            self.rear -= 1
        return value

    def getFront(self):
        return None if self.isEmpty() else self._items[0]

    def getRear(self):
        return None if self.isEmpty() else self._items[-1]

    def isEmpty(self) -> bool:
        return self.front == -1

    def size(self) -> int:
        return len(self._items)