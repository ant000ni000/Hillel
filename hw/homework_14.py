import multiprocessing
import time

def factorial(number):
    result = 1
    for i in range(1, number + 1):
        result *= i
    return result


def calculate_part(numbers):
    start, end = numbers
    result = 1
    for i in range(start, end + 1):
        result *= i
    return result



number = 1000
#прослідовний варіант
start_time = time.perf_counter()
result = factorial(number)
end_time = time.perf_counter()

print("Multiprocessor result:", result)
print("Used time:", end_time - start_time)


#багатопроцесорний варіант
start_time = time.perf_counter()
processes = multiprocessing.cpu_count()
chunk_size = number // processes
chunks = []

for i in range(processes):
    start = i * chunk_size + 1
    if i == processes - 1:
        end = number
    else:
        end = start + chunk_size - 1
    chunks.append((start, end))

with multiprocessing.Pool() as pool:
    results = pool.map(calculate_part, chunks)
total = 1
for result in results:
    total *= result

end_time = time.perf_counter()

print("Multiprocessor result:", total)
print("Used time:", end_time - start_time)


