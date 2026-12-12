import multiprocessing
import time


def burn():
    while True:
        pass


if __name__ == "__main__":
    for _ in range(4):
        multiprocessing.Process(target=burn).start()
    print("Burning CPU on 4 cores. Press Ctrl+C to stop.")
    time.sleep(600)