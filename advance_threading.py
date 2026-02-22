from concurrent.futures import ThreadPoolExecutor
import time

def print_numbers(lst):
    time.sleep(1)
    return f"Numbers = {lst}"

lst = [1,2,3,4,5,6,7,8,9,0]

with ThreadPoolExecutor(max_workers=3) as executor:
    result = list(executor.map(print_numbers,lst))

print(result)