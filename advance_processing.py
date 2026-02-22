from concurrent.futures import ProcessPoolExecutor
import time

def print_squares(number):
    time.sleep(1)
    return f"Square = {number*number}"


if __name__=='__main__':
    num = [1,2,3,4,5,6]

    with ProcessPoolExecutor(max_workers=2) as executer:
        result = executer.map(print_squares,num)

    for r in result:
        print(r)