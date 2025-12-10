"""
Threading Example
This program demonstrates the use of threading in Python to execute multiple tasks concurrently.
"""

import threading
import time

def print_numbers():
    """Function to print numbers from 1 to 5"""
    for i in range(1, 6):
        print(f"Thread 1 - Number: {i}")
        time.sleep(1)

def print_letters():
    """Function to print letters from A to E"""
    letters = ['A', 'B', 'C', 'D', 'E']
    for letter in letters:
        print(f"Thread 2 - Letter: {letter}")
        time.sleep(1)

def print_squares():
    """Function to print squares of numbers from 1 to 5"""
    for i in range(1, 6):
        print(f"Thread 3 - Square of {i}: {i**2}")
        time.sleep(1)

def main():
    """Main function to create and start threads"""
    print("Starting threading example...\n")
    
    # Create threads
    thread1 = threading.Thread(target=print_numbers, name="NumberThread")
    thread2 = threading.Thread(target=print_letters, name="LetterThread")
    thread3 = threading.Thread(target=print_squares, name="SquareThread")
    
    # Start threads
    start_time = time.time()
    thread1.start()
    thread2.start()
    thread3.start()
    
    # Wait for all threads to complete
    thread1.join()
    thread2.join()
    thread3.join()
    
    end_time = time.time()
    
    print(f"\nAll threads completed!")
    print(f"Total execution time: {end_time - start_time:.2f} seconds")
    print(f"Active threads: {threading.active_count()}")

if __name__ == "__main__":
    main()

# Threading example demonstrates concurrent execution of multiple tasks
