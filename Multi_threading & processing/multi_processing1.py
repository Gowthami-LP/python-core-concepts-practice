
import multiprocessing
import time

def task(name):
    print(f"{name} started")

    time.sleep(2)

    print(f"{name} completed")

if __name__ == "__main__":

    start_time = time.time()

    # Create processes
    p1 = multiprocessing.Process(
        target=task,
        args=("Process 1",)
    )

    p2 = multiprocessing.Process(
        target=task,
        args=("Process 2",)
    )

    p3 = multiprocessing.Process(
        target=task,
        args=("Process 3",)
    )

    # Start processes
    p1.start()
    p2.start()
    p3.start()

    # Wait for processes
    p1.join()
    p2.join()
    p3.join()

    end_time = time.time()

    print("Total execution time:", end_time - start_time)
