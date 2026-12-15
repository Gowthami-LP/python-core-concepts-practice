
import threading
import time

def task(name):
    print(f"{name} started")

    time.sleep(2)

    print(f"{name} completed")

start_time = time.time()

# Create threads
t1 = threading.Thread(target=task, args=("Task 1",))
t2 = threading.Thread(target=task, args=("Task 2",))
t3 = threading.Thread(target=task, args=("Task 3",))
# Start threads
t1.start()
t2.start()
t3.start()
# Wait for all threads to finish
t1.join()
t2.join()
t3.join()

end_time = time.time()

print("Total execution time:", end_time - start_time)
