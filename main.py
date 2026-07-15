# 1. Import your queue implementations directly from the same directory
from thread_safe_queue_lib import ThreadSafeQueue
# from deque_queue import DequeQueue  # Uncomment this to test Deque later!

def run_queue_demonstration(queue_instance):
    """
    Demonstrates and tests all Queue ADT operations, verifying pointer changes,
    normal behavior, and safety guards (overflow/underflow).
    """
    print("=" * 60)
    print(f" TESTING IMPLEMENTATION: {type(queue_instance).__name__.upper()} ")
    print("=" * 60)

    # ----------------------------------------------------
    # PHASE 1: Initial Empty State & Safety Checks (isEmpty, size, getFront, getRear)
    # ----------------------------------------------------
    print("\n--- Phase 1: Checking Initial (Empty) State ---")
    print(f"Is the queue empty? {queue_instance.isEmpty()}")  # Expects: True (FRONT == -1)
    print(f"Current Queue Size: {queue_instance.size()}")     # Expects: 0
    print(f"getFront() on empty: {queue_instance.getFront()}") # Expects: None
    print(f"getRear() on empty:  {queue_instance.getRear()}")  # Expects: None
    
    # ----------------------------------------------------
    # PHASE 2: Enqueue Operations (Including Overflow)
    # ----------------------------------------------------
    print("\n--- Phase 2: Enqueuing Items (Adding to Back) ---")
    
    # Enqueue first element (This should set FRONT pointer to 0)
    print("Action: Enqueuing 'Document A'")
    queue_instance.enqueue("Document A")
    
    # Enqueue more elements
    print("\nAction: Enqueuing 'Document B' and 'Document C'")
    queue_instance.enqueue("Document B")
    queue_instance.enqueue("Document C")

    # Verify state after enqueuing
    print(f"\nQueue Size: {queue_instance.size()}")           # Expects: 3
    print(f"Is the queue empty? {queue_instance.isEmpty()}")  # Expects: False
    
    # Test Overflow (Attempting to exceed capacity)
    print("\nAction: Attempting to enqueue a 4th item (exceeding capacity of 3)")
    queue_instance.enqueue("Document D")  # Should trigger the capacity guard
    
    # ----------------------------------------------------
    # PHASE 3: Peek Operations (getFront & getRear)
    # ----------------------------------------------------
    print("\n--- Phase 3: Peek Operations ---")
    # getFront: traditional peek
    print(f"Standard Peek [getFront()]: {queue_instance.getFront()}")  # Expects: Document A
    # getRear: specialized peek
    print(f"Specialized Peek [getRear()]: {queue_instance.getRear()}") # Expects: Document C

    # ----------------------------------------------------
    # PHASE 4: Dequeue Operations (Including Underflow)
    # ----------------------------------------------------
    print("\n--- Phase 4: Dequeuing Items (Removing from Front) ---")
    
    # Process/Dequeue the first item
    removed_item_1 = queue_instance.dequeue()
    print(f"Successfully Dequeued: '{removed_item_1}'")  # Expects: Document A
    print(f"New standard peek [getFront()]: {queue_instance.getFront()}")  # Expects: Document B
    print(f"Queue Size: {queue_instance.size()}")  # Expects: 2
    
    # Dequeue the rest to verify the pointer reset back to -1
    print("\nAction: Dequeuing remaining elements to empty the queue")
    removed_item_2 = queue_instance.dequeue()  # Removes: Document B
    removed_item_3 = queue_instance.dequeue()  # Removes: Document C
    print(f"Successfully Dequeued: '{removed_item_2}' and '{removed_item_3}'")
    
    print(f"\nIs the queue empty now? {queue_instance.isEmpty()}")  # Expects: True
    
    # Test Underflow (Attempting to dequeue from an empty queue)
    print("\nAction: Attempting to dequeue from an empty queue (Testing Underflow Guard)")
    try:
        queue_instance.dequeue()
    except IndexError as e:
        print(f"Caught Expected Error: {e}")

    print("=" * 60)
    print(" DEMONSTRATION COMPLETE ")
    print("=" * 60)


if __name__ == "__main__":
    # Create an instance of your List-based Queue with a capacity limit of 3
    test_queue = ThreadSafeQueue(capacity=3)
    
    # Pass it to our abstract-friendly runner!
    run_queue_demonstration(test_queue)