import threading
import time
import urllib.request

urls_list = [
    "https://www.youtube.com",
    "https://wikipedia.org",
    "https://www.google.com",
    "https://www.djangoproject.com",
    "https://www.codewars.com/"]

def downlod_file(url, num):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=10) as res:
            data = res.read()
            print(f"File {num} downloaded from {url}, size: {len(data)} bytes")
    except Exception as err:
        print(f"Error while downloading {url}: {err}")


def run_seqential(urls):
    print("Start seqential download")
    t_start = time.time()

    for index, link in enumerate(urls, 1):
        downlod_file(link, index)

    t_end = time.time()
    return t_end - t_start


def run_multithred(urls):
    print("\n--- Start multithreding downlod ---")
    t_start = time.time()

    threds = []
    for index, link in enumerate(urls, 1):
        t = threading.Thread(target=downlod_file, args=(link, index))
        threds.append(t)
        t.start()

    for t in threds:
        t.join()

    t_end = time.time()
    return t_end - t_start


if __name__ == "__main__":
    seq_res = run_seqential(urls_list)
    thr_res = run_multithred(urls_list)

    print("\n--- Results ---")
    print(f"Seqential time: {round(seq_res, 2)} sec")
    print(f"Multithreding time: {round(thr_res, 2)} sec")
