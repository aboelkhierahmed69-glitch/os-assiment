"""
Deadlock Example
This program demonstrates a deadlock situation and how to avoid it using proper lock ordering.
"""

import threading
import time

# Create two locks
lock1 = threading.Lock()
lock2 = threading.Lock()

def task1_deadlock():
    """Task 1 that can cause deadlock"""
    print("Task 1: Trying to acquire lock1...")
    with lock1:
        print("Task 1: Acquired lock1")
        time.sleep(1)
        
        print("Task 1: Trying to acquire lock2...")
        with lock2:
            print("Task 1: Acquired lock2")
            print("Task 1: Completed successfully")

def task2_deadlock():
    """Task 2 that can cause deadlock"""
    print("Task 2: Trying to acquire lock2...")
    with lock2:
        print("Task 2: Acquired lock2")
        time.sleep(1)
        
        print("Task 2: Trying to acquire lock1...")
        with lock1:
            print("Task 2: Acquired lock1")
            print("Task 2: Completed successfully")

def task1_safe():
    """Task 1 with proper lock ordering to avoid deadlock"""
    print("Task 1 (Safe): Trying to acquire lock1...")
    with lock1:
        print("Task 1 (Safe): Acquired lock1")
        time.sleep(1)
        
        print("Task 1 (Safe): Trying to acquire lock2...")
        with lock2:
            print("Task 1 (Safe): Acquired lock2")
            print("Task 1 (Safe): Completed successfully")

def task2_safe():
    """Task 2 with proper lock ordering to avoid deadlock"""
    print("Task 2 (Safe): Trying to acquire lock1...")
    with lock1:
        print("Task 2 (Safe): Acquired lock1")
        time.sleep(1)
        
        print("Task 2 (Safe): Trying to acquire lock2...")
        with lock2:
            print("Task 2 (Safe): Acquired lock2")
            print("Task 2 (Safe): Completed successfully")

def demonstrate_deadlock():
    """Demonstrate deadlock scenario"""
    print("\n=== DEADLOCK SCENARIO ===")
    print("WARNING: This may cause a deadlock. Press Ctrl+C to stop if it hangs.\n")
    
    thread1 = threading.Thread(target=task1_deadlock, name="Thread1-Deadlock")
    thread2 = threading.Thread(target=task2_deadlock, name="Thread2-Deadlock")
    
    thread1.start()
    thread2.start()
    
    # Wait for a limited time to avoid infinite waiting
    thread1.join(timeout=5)
    thread2.join(timeout=5)
    
    if thread1.is_alive() or thread2.is_alive():
        print("\n!!! DEADLOCK DETECTED !!!")
        print("Threads are stuck waiting for each other.")
    else:
        print("\nNo deadlock occurred in this run.")

def demonstrate_safe():
    """Demonstrate safe execution without deadlock"""
    print("\n=== SAFE SCENARIO (No Deadlock) ===\n")
    
    thread1 = threading.Thread(target=task1_safe, name="Thread1-Safe")
    thread2 = threading.Thread(target=task2_safe, name="Thread2-Safe")
    
    thread1.start()
    thread2.start()
    
    thread1.join()
    thread2.join()
    
    print("\nBoth threads completed successfully without deadlock!")

def main():
    """Main function"""
    print("Deadlock Demonstration Program")
    print("=" * 50)
    
    # Comment out the deadlock demonstration to avoid hanging
    # Uncomment the line below to see deadlock in action
    # demonstrate_deadlock()
    
    # Demonstrate safe approach
    demonstrate_safe()

if __name__ == "__main__":
    main()

# Deadlock example shows how circular wait conditions can cause system deadlock
