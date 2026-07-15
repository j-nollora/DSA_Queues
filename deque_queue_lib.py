from collections import deque
# Import the shared blueprint directly from your ADT file in the same directory
from queue_adt import Queue

class DequeQueue(Queue):
    """
    Concrete implementation of the Queue ADT using collections.deque.
    Preferred over standard lists because front operations take O(1) time.
    """
    def __init__(self, capacity=5):
        # Initialize an optimized, C-based deque as internal storage
        self._items = deque()
        self.capacity = capacity
        self.front = -1
        self.rear = -1

    def isFull(self) -> bool:
        """Helper method to check if the queue has reached its capacity."""
        return len(self._items) >= self.capacity

    def enqueue(self, item) -> None:
        # 1. Check if the queue is full to avoid overflow
        if self.isFull():
            print(f"⚠️ Overflow Error: Cannot enqueue '{item}'. The queue is full.")
            return

        # 2. If inserting the very first element, the FRONT pointer updates to 0
        if self.isEmpty():
            self.front = 0
        
        # 3. The REAR index is then incremented by 1
        self.rear += 1
        
        # 4. Finally, place the new element into the container
        self._items.append(item)
        print(f"Successfully enqueued: {item} (FRONT: {self.front}, REAR: {self.rear})")

    def dequeue(self):
        # 1. First checks if the queue is empty to prevent underflow
        if self.isEmpty():
            raise IndexError("❌ Underflow Error: Dequeue from an empty queue")

        # 2. Retrieves and removes the front value instantly in O(1) time
        value = self._items.popleft()
        
        # 3. If this was the last element in the queue, both FRONT and REAR reset back to -1
        if len(self._items) == 0:
            self.front = -1
            self.rear = -1
        else:
            # Otherwise, the REAR index shifts down because the collection shortened
            self.rear -= 1
            
        return value

    def getFront(self):
        # Traditional peek: returns the item at the front pointer
        if self.isEmpty():
            return None
        return self._items[0]

    def getRear(self):
        # Specialized peek: returns the newest item added at the rear pointer
        if self.isEmpty():
            return None
        return self._items[-1]

    def isEmpty(self) -> bool:
        # Evaluates the pointers safety check
        return self.front == -1

    def size(self) -> int:
        # Returns the total number of elements inside the container
        return len(self._items)