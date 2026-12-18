import random
import multiprocessing
import time

def count_numbers(numbers):
    total = 0
    for number in numbers:
        if number > 0 and number % 2 == 0:
            total += number
    return total


def split_list(numbers, parts):
    chunk_size = len(numbers) // parts
    chunks = []

    for i in range(parts):
        start = i * chunk_size
        if i == parts - 1:
            end = len(numbers)
        else:
            end = start + chunk_size
        chunks.append(numbers[start:end])
    return chunks

numbers = []
for i in range(1000000):
    numbers.append(random.randint(-100, 1000))

#послідовний варіант
start_time = time.perf_counter()
result = count_numbers(numbers)
end_time = time.perf_counter()

print("Squal result:", result)
print("Used time:", end_time - start_time)

#багатопроцесорний варіант
start_time = time.perf_counter()
chunks = split_list(numbers, multiprocessing.cpu_count())
with multiprocessing.Pool() as pool:
    results = pool.map(count_numbers, chunks)

total = sum(results)
end_time = time.perf_counter()

print("\nMultiprosseser result:", total)
print("Used time:", end_time - start_time)
