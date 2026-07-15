# Import the shared blueprint directly from your ADT file in the same directory
from queue_adt import Queue

class FixedArrayQueue(Queue):
    """
    Concrete implementation of the Queue ADT using a fixed-size array 
    with manual FRONT and REAR tracking pointers.
    """
    def __init__(self, capacity=5):
        # Pre-allocate a static-sized array with None placeholders
        self.capacity = capacity
        self._items = [None] * capacity  
        self.front = -1  # Pointer to the index of the first element
        self.rear = -1   # Pointer to the index of the last element

    def isFull(self) -> bool:
        """Determines if the static array is full based on the REAR pointer index."""
        return self.rear == self.capacity - 1

    def enqueue(self, item) -> None:
        # 1. First checks if the queue is full to avoid overflow
        if self.isFull():
            print(f"⚠️ Overflow Error: Cannot enqueue '{item}'. The queue is full.")
            return

        # 2. If it is inserting the very first element, the FRONT pointer updates to 0
        if self.isEmpty():
            self.front = 0

        # 3. The REAR index is then incremented by 1
        self.rear += 1

        # 4. Finally, the new element is placed directly into the position pointed to by REAR
        self._items[self.rear] = item
        print(f"Successfully enqueued: {item} (FRONT: {self.front}, REAR: {self.rear})")

    def dequeue(self):
        # 1. First checks if the queue is empty to prevent underflow
        if self.isEmpty():
            raise IndexError("❌ Underflow Error: Dequeue from an empty queue")

        # 2. It retrieves and returns the value currently located at the FRONT pointer
        value = self._items[self.front]
        
        # Optional: Clear the slot in the static array to free reference
        self._items[self.front] = None 

        # 3. If this was the last element in the queue, both FRONT and REAR are reset back to -1
        if self.front == self.rear:
            self.front = -1
            self.rear = -1
        else:
            # Otherwise, the FRONT index is then incremented by 1 to move to the next item
            self.front += 1
            
        return value

    def getFront(self):
        # Standard peek: view FRONT item safely
        if self.isEmpty():
            return None
        return self._items[self.front]

    def getRear(self):
        # Specialized peek: view REAR item safely
        if self.isEmpty():
            return None
        return self._items[self.rear]

    def isEmpty(self) -> bool:
        # a safety check that determines if FRONT == -1 (completely empty)
        return self.front == -1

    def size(self) -> int:
        # If the queue is empty, size is 0.
        # Otherwise, size is calculated mathematically using the pointer positions.
        if self.isEmpty():
            return 0
        return (self.rear - self.front) + 1