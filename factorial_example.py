import multiprocessing
import time
import sys
import math

sys.set_int_max_str_digits(100000)

def print_factorial(num):
    return f"Factorial = {math.factorial(num)}"

if __name__=='__main__':
    lst = [1000,3000,8000]

    t1 = time.time()
    with multiprocessing.Pool() as p:
        result = p.map(print_factorial,lst)
    
    end = time.time()
    print(result)
    print(f"End time = {t1-end}")
    
