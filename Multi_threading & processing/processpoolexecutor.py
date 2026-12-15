
from concurrent.futures import ProcessPoolExecutor

def calculate_square(number):
    return number * number


if __name__ == "__main__":

    numbers = [10, 20, 30, 40, 50]

    with ProcessPoolExecutor(max_workers=4) as executor:

        results = executor.map(calculate_square, numbers)

        for result in results:
            print(result)
