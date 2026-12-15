
import multiprocessing

def worker(queue):
    queue.put("Hello from child process")


if __name__ == "__main__":

    queue = multiprocessing.Queue()

    process = multiprocessing.Process(
        target=worker,
        args=(queue,)
    )
    process.start()

    message = queue.get()

    process.join()

    print(message)
