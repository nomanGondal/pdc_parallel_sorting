# runner command: python search.py

import pandas as pd
from multiprocessing import Pool, cpu_count
import time



def binary_search_chunk(args):
    chunk, target = args
    low = 0
    high = len(chunk) - 1

    while low <= high:
        mid = (low + high) // 2
        fp_value, name = chunk[mid]

        if fp_value == target:
            return name
        elif target < fp_value:
            high = mid - 1
        else:
            low = mid + 1

    return None



def parallel_binary_search(database, target, num_cores=8):
    t_chunk_start = time.perf_counter()

    chunk_size = len(database) // num_cores
    chunks = []

    for i in range(num_cores):
        start = i * chunk_size
        end = len(database) if i == num_cores - 1 else (i + 1) * chunk_size
        chunks.append(database[start:end])

    t_chunk_end = time.perf_counter()

    t_search_start = time.perf_counter()

    with Pool(processes=num_cores) as pool:
        results = pool.map(
            binary_search_chunk,
            [(chunk, target) for chunk in chunks]
        )

    t_search_end = time.perf_counter()

    for result in results:
        if result is not None:
            return result, (t_chunk_end - t_chunk_start), (t_search_end - t_search_start)

    return None, (t_chunk_end - t_chunk_start), (t_search_end - t_search_start)


if __name__ == "__main__":
    TOTAL_START = time.perf_counter()

    FILE_NAME = "sortfingerprint.xlsx"

    t_load_start = time.perf_counter()
    print(" Loading dataset...")
    df = pd.read_excel(FILE_NAME)
    t_load_end = time.perf_counter()

    t_convert_start = time.perf_counter()
    DATABASE = list(zip(df.iloc[:, 0], df.iloc[:, 1]))
    t_convert_end = time.perf_counter()

    print(f" Dataset loaded: {len(DATABASE)} records")
    print(f" CPU Logical Cores Available: {cpu_count()}")

    fingerprint = int(input("Enter fingerprint value: "))

    
    person, chunk_time, search_time = parallel_binary_search(
        DATABASE, fingerprint, num_cores=8
    )

    TOTAL_END = time.perf_counter()

    print("\n⏱ TIMING DETAILS")
    print(f" Dataset loading time      : {t_load_end - t_load_start:.4f} seconds")
    print(f" Dataset conversion time   : {t_convert_end - t_convert_start:.4f} seconds")
    print(f" Chunk partitioning time   : {chunk_time:.4f} seconds")
    print(f" Parallel search time      : {search_time:.4f} seconds")
    print(f" Total execution time      : {TOTAL_END - TOTAL_START:.4f} seconds")

    if person:
        print(f"\n Verified person name is: {person}")
    else:
        print("\n Person not exist")