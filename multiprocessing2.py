import multiprocessing
import time

def print_squares():
    time.sleep(1)
    for i in range(5):
        print(f"Square of {i} is : {i*i}")

def print_cubes():
    time.sleep(1.5)
    for i in range(5):
        print(f"Cube of {i} is : {i*i*i}")


if __name__=='__main__': #Entry point
    t = time.time()
    p1 = multiprocessing.Process(target=print_squares)
    p2 = multiprocessing.Process(target=print_cubes)

    p1.start()
    p2.start()


    p1.join()
    p2.join()
    print(f"Finished time = {time.time()-t}")