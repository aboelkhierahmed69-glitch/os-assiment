"""
Semaphore Example
This program demonstrates the use of semaphores to control access to a limited resource.
"""

import threading
import time
import random

# Create a semaphore that allows 3 concurrent accesses
semaphore = threading.Semaphore(3)

# Shared counter to track active threads
active_threads = 0
counter_lock = threading.Lock()

def access_resource(thread_id):
    """Function that simulates accessing a limited resource"""
    global active_threads
    
    print(f"Thread {thread_id}: Waiting to access the resource...")
    
    # Acquire semaphore
    semaphore.acquire()
    
    try:
        with counter_lock:
            active_threads += 1
            current_active = active_threads
        
        print(f"Thread {thread_id}: Accessing resource (Active threads: {current_active})")
        
        # Simulate some work with the resource
        work_time = random.uniform(1, 3)
        time.sleep(work_time)
        
        print(f"Thread {thread_id}: Finished accessing resource (worked for {work_time:.2f}s)")
        
    finally:
        with counter_lock:
            active_threads -= 1
        
        # Release semaphore
        semaphore.release()
        print(f"Thread {thread_id}: Released resource")

def bounded_buffer_example():
    """Demonstrate semaphore usage with a bounded buffer"""
    print("\n=== Bounded Buffer Example ===\n")
    
    buffer = []
    buffer_size = 5
    
    # Semaphores for producer-consumer
    empty = threading.Semaphore(buffer_size)  # Count of empty slots
    full = threading.Semaphore(0)  # Count of full slots
    mutex = threading.Lock()  # Mutual exclusion for buffer access
    
    def producer(producer_id):
        """Producer function"""
        for i in range(3):
            item = f"Item-{producer_id}-{i}"
            
            empty.acquire()  # Wait for empty slot
            
            with mutex:
                buffer.append(item)
                print(f"Producer {producer_id}: Produced {item} (Buffer size: {len(buffer)})")
            
            full.release()  # Signal that buffer has new item
            time.sleep(random.uniform(0.5, 1.5))
    
    def consumer(consumer_id):
        """Consumer function"""
        for i in range(3):
            full.acquire()  # Wait for full slot
            
            with mutex:
                item = buffer.pop(0)
                print(f"Consumer {consumer_id}: Consumed {item} (Buffer size: {len(buffer)})")
            
            empty.release()  # Signal that buffer has empty slot
            time.sleep(random.uniform(0.5, 1.5))
    
    # Create producer and consumer threads
    producers = [threading.Thread(target=producer, args=(i,)) for i in range(2)]
    consumers = [threading.Thread(target=consumer, args=(i,)) for i in range(2)]
    
    # Start all threads
    for p in producers:
        p.start()
    for c in consumers:
        c.start()
    
    # Wait for all threads to complete
    for p in producers:
        p.join()
    for c in consumers:
        c.join()
    
    print("\nBounded buffer example completed!")

def main():
    """Main function"""
    print("Semaphore Demonstration Program")
    print("=" * 50)
    print("Semaphore limit: 3 concurrent accesses\n")
    
    # Create 8 threads trying to access the resource
    threads = []
    for i in range(8):
        thread = threading.Thread(target=access_resource, args=(i+1,))
        threads.append(thread)
    
    # Start all threads
    start_time = time.time()
    for thread in threads:
        thread.start()
        time.sleep(0.2)  # Small delay between thread starts
    
    # Wait for all threads to complete
    for thread in threads:
        thread.join()
    
    end_time = time.time()
    
    print(f"\n{'=' * 50}")
    print(f"All threads completed!")
    print(f"Total execution time: {end_time - start_time:.2f} seconds")
    
    # Demonstrate bounded buffer
    bounded_buffer_example()

if __name__ == "__main__":
    main()

# Semaphore example demonstrates resource access control with limited concurrent access
