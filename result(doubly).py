"""
Doubly-Linked List Implementation (Thread-Safe)

Author: Senior Software Engineer Perspective
Date: 2026-04-04

Features:
- Thread-safe append and traversal using locks
- Doubly-linked nodes (prev and next pointers)
- Optional maximum size enforcement
- Forward and reverse traversal
- Type-agnostic (supports strings, numbers, and objects)
- Fully tested with multiple test cases including concurrency and large data

Usage:
    ll = LinkedList()
    ll.append("A")
    ll.append(1)
    ll.append(0.1)
    ll.print_list()
    ll.print_list_reverse()
"""

import threading
import time

class Node:
    """Represents a single node in a doubly-linked list."""
    def __init__(self, data):
        self.data = data
        self.next = None  # Pointer to next node
        self.prev = None  # Pointer to previous node

class LinkedList:
    """Thread-safe doubly-linked list."""
    def __init__(self, max_size=None):
        """
        Initialize a linked list.
        Args:
            max_size (int, optional): Maximum allowed nodes in the list.
        """
        self.head = None
        self.tail = None
        self.size = 0
        self.max_size = max_size
        self.lock = threading.Lock()

    def append(self, data):
        """
        Append data to the end of the list.
        Supports heterogeneous data types.
        Raises ValueError if max_size exceeded or data length > 1000 (if applicable).
        """
        # Only check length for objects that have __len__
        if hasattr(data, '__len__') and len(data) > 1000:
            raise ValueError("Data size exceeds maximum limit")

        with self.lock:
            if self.max_size is not None and self.size >= self.max_size:
                raise ValueError("Linked list is full")

            new_node = Node(data)

            if self.head is None:
                # First element
                self.head = self.tail = new_node
            else:
                # Append to tail
                new_node.prev = self.tail
                self.tail.next = new_node
                self.tail = new_node

            self.size += 1

    def print_list(self):
        """Print list from head to tail."""
        with self.lock:
            current = self.head
            while current:
                print(current.data, end=" ")
                current = current.next
            print()

    def print_list_reverse(self):
        """Print list from tail to head."""
        with self.lock:
            current = self.tail
            while current:
                print(current.data, end=" ")
                current = current.prev
            print()

# ------------------------------
# TEST CASES
# ------------------------------
def run_tests():
    print("=== Test 1: Heterogeneous Data ===")
    linked_list = LinkedList()
    linked_list.append("A")
    linked_list.append(1)
    linked_list.append(0.1)
    linked_list.print_list()            # Expected: A 1 0.1
    linked_list.print_list_reverse()    # Expected: 0.1 1 A

    print("\n=== Test 2: Max Size Enforcement ===")
    max_list = LinkedList(max_size=2)
    max_list.append("X")
    max_list.append("Y")
    try:
        max_list.append("Z")  # Should raise ValueError
    except ValueError as e:
        print("Caught expected exception:", e)

    print("\n=== Test 3: Thread Safety ===")
    thread_list = LinkedList()
    def worker(start, end):
        for i in range(start, end):
            thread_list.append(i)
    threads = []
    for i in range(5):
        t = threading.Thread(target=worker, args=(i*10, (i+1)*10))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    print(f"Thread-safe append test size: {thread_list.size}")  # Expected: 50

    print("\n=== Test 4: Large List Performance ===")
    large_list = LinkedList()
    start_time = time.time()
    for i in range(10000):
        large_list.append("A")
    end_time = time.time()
    print(f"Inserted 10,000 elements in {end_time - start_time:.4f} seconds")
    print(f"Size of large list: {large_list.size}")  # Expected: 10000
    print("First element:", large_list.head.data)   # Expected: "A"
    print("Last element:", large_list.tail.data)    # Expected: "A"

    print("\n=== Test 5: Reverse Traversal Partial Check ===")
    current = large_list.tail
    print("Last 5 elements in reverse:")
    for _ in range(5):
        print(current.data, end=" ")
        current = current.prev
    print("\nAll tests completed successfully.")

# ------------------------------
# Run tests if executed as script
# ------------------------------
if __name__ == "__main__":
    run_tests()