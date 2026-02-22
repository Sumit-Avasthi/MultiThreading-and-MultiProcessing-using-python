import threading
import time

def print_number():
    for i in range(5):
        time.sleep(2) #Input / Output Operation
        print(f"Number = {i}")

def print_letter():
    for letter in "abcde":
        time.sleep(2) # I/O Operation
        print(f"Letter = {letter}")


#Creating two threads
t1 = threading.Thread(target=print_number)
t2 = threading.Thread(target=print_letter)


t = time.time()
t1.start()
t2.start()


t1.join()
t2.join()


finished_time = time.time()-t
print(f"Finished Time is {finished_time}")