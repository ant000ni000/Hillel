import csv
from itertools import islice

def read_sales(file_path="data/sales.csv", chunk_size=20):
    with open(file_path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        while True:
            chunk = list(islice(reader, chunk_size))
            if not chunk:
                break
            yield chunk