from queue import Queue as BuiltInQueue
# Import the shared blueprint directly from your ADT file in the same directory
from queue_adt import Queue

class ThreadSafeQueue(Queue):
    """
    Concrete implementation of the Queue ADT wrapping Python's built-in queue.Queue.
    Provides a thread-safe FIFO queue structure.
    """
    def __init__(self, capacity=5):
        # Initialize Python's built-in thread-safe queue with a max size
        self._items = BuiltInQueue(maxsize=capacity)
        self.capacity = capacity
        self.front = -1
        self.rear = -1

    def isFull(self) -> bool:
        """Uses the built-in full() method to safety-check capacity limits."""
        return self._items.full()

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
        
        # 4. Use put_nowait to add the item without blocking the thread
        self._items.put_nowait(item)
        print(f"Successfully enqueued: {item} (FRONT: {self.front}, REAR: {self.rear})")

    def dequeue(self):
        # 1. First checks if the queue is empty to prevent underflow
        if self.isEmpty():
            raise IndexError("❌ Underflow Error: Dequeue from an empty queue")

        # 2. Retrieves and removes the front value instantly in a thread-safe manner
        # Use get_nowait() to prevent the thread from waiting/blocking if empty
        value = self._items.get_nowait()
        
        # 3. If this was the last element in the queue, both FRONT and REAR reset back to -1
        if self._items.empty():
            self.front = -1
            self.rear = -1
        else:
            # Otherwise, the REAR index shifts down because the collection shortened
            self.rear -= 1
            
        return value

    def getFront(self):
        # Traditional peek: get front item without removing it
        if self.isEmpty():
            return None
        # queue.Queue does not natively support indexing, so we access its underlying deque
        return self._items.queue[0]

    def getRear(self):
        # Specialized peek: get newest back item without removing it
        if self.isEmpty():
            return None
        # Accesses the last item in the underlying queue container
        return self._items.queue[-1]

    def isEmpty(self) -> bool:
        # Evaluates safety check using pointers (matching the ADT spec)
        return self.front == -1

    def size(self) -> int:
        # Returns the total number of elements inside utilizing qsize()
        return self._items.qsize()