import threading
import time


def search_text(file_name, search_word, results):
    count = 0
    with open(file_name, "r", encoding="utf-8") as file:
        text = file.read()
        count = text.count(search_word)
    results[file_name] = count



files = ["file_1.txt", "file_2.txt", "file_3.txt", "file_4.txt"]
search_word = "Python"

#це послдовний варіант
start_time = time.perf_counter()

results = {}
for file_name in files:
    search_text(file_name, search_word, results)
end_time = time.perf_counter()

print("Sequent result:")
for file_name, count in results.items():
    print(file_name, ":", count)
print("Used time:", end_time - start_time)


#це багатопоточний варіант
start_time = time.perf_counter()

results = {}
threads = []

for file_name in files:
    thread = threading.Thread(target=search_text,args=(file_name, search_word, results))
    threads.append(thread)
    thread.start()
for thread in threads:
    thread.join()
end_time = time.perf_counter()
print("Multithreaded result:")
for file_name, count in results.items():
    print(file_name, ":", count)
print("Used time:", end_time - start_time)



