## multi threading
## when to use multi threading 
## ---> I/O bound task : task that spend more time waiting for i/o operations (example: file operations, network request)
## ---> concurrent execution : when you want to improve the throughput of your application by performing multiple operation concurrently.

import threading
import time

def print_numbers():
  for i in range(5):
    time.sleep(2)
    print(f"number:{i}")

def print_letter():
  for letter in "abcde":
    time.sleep(2)
    print(f"letter: {letter}")

## creating two threads
t1 = threading.Thread(target=print_numbers)
t2 = threading.Thread(target=print_letter)

## executing function

t = time.time()

## start thread
t1.start()
t2.start()

## wait for the thread to complete
t1.join()
t2.join()

finished_time = time.time()-t
print(finished_time)