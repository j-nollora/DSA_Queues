from abc import ABC, abstractmethod

class Queue(ABC):
    """
    The shared Abstract Data Type (ADT) interface for all Queue versions.
    Defines the contract and required operations for a First-In, First-Out (FIFO) queue.
    """

    @abstractmethod
    def enqueue(self, item) -> None:
        """
        Add an element to the back of the queue.
        
        Requirements:
        1. Must first check if the queue is full to avoid an Overflow error.
        2. If inserting the very first element, the FRONT pointer must update to 0.
        3. The REAR index is then incremented by 1.
        4. Finally, the new element is placed directly into the position pointed to by REAR.
        """
        pass

    @abstractmethod
    def dequeue(self):
        """
        Remove and return the front element of the queue.
        
        Requirements:
        1. Must first check if the queue is empty to prevent an Underflow error.
        2. Retrieves and returns the value currently located at the FRONT pointer.
        3. The FRONT index is then incremented by 1 to move to the next item.
        4. If this was the last element in the queue, both FRONT and REAR must be reset back to -1.
        """
        pass

    @abstractmethod
    def getFront(self):
        """
        Traditional, standard peek() operation for a Queue.
        
        Requirements:
        - Because a queue is First-In, First-Out (FIFO), it returns the next item 
          to be processed (located at the FRONT pointer) without removing it.
        - Must evaluate pointer safety (e.g., return None or raise an error if the queue is empty).
        """
        pass

    @abstractmethod
    def getRear(self):
        """
        A specialized peek operation.
        
        Requirements:
        - Returns the newest item added to the back (located at the REAR pointer) without removing it.
        - Must evaluate pointer safety (e.g., return None or raise an error if the queue is empty).
        """
        pass

    @abstractmethod
    def isEmpty(self) -> bool:
        """
        A safety check and boolean query that determines if a queue contains any elements.
        
        Requirements:
        - It evaluates the pointers—returning True if FRONT == -1 (meaning the queue is 
          completely empty) and False if it contains data.
        - Primarily used as a guard clause to prevent errors before attempting to dequeue or peek.
        """
        pass

    @abstractmethod
    def size(self) -> int:
        """
        Returns the size of the queue.
        
        Requirements:
        - Must return the total number of elements currently inside the container.
        """
        pass