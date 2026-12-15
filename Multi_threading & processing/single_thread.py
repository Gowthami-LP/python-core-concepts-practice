
import time

def task(name):
    print(f"{name} started")

    time.sleep(2)  # Simulates waiting for an operation

    print(f"{name} completed")


start_time = time.time()

task("Task 1")
task("Task 2")
task("Task 3")

end_time = time.time()

print("Total execution time:", end_time - start_time)
