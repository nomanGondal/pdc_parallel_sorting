# Usage: python parallel_merge_sort_multitype.py input.xlsx output.xlsx column_index
import sys
import pandas as pd
import time
from multiprocessing import Pool, cpu_count

# Merge Sort 
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

# Function for multiprocessing 
def parallel_merge_sort(arr):
    n_cores = cpu_count()
    size = len(arr)
    if size < n_cores*2:  # if dataset small, run sequential
        return merge_sort(arr)

    # Split array into chunks
    chunk_size = (size + n_cores - 1) // n_cores  # ceil division
    chunks = [arr[i*chunk_size : (i+1)*chunk_size] for i in range(n_cores)]

    # Create pool and sort chunks in parallel
    with Pool(processes=n_cores) as pool:
        sorted_chunks = pool.map(merge_sort, chunks)

    # Merge all sorted chunks sequentially
    while len(sorted_chunks) > 1:
        merged_chunks = []
        for i in range(0, len(sorted_chunks), 2):
            if i+1 < len(sorted_chunks):
                merged_chunks.append(merge(sorted_chunks[i], sorted_chunks[i+1]))
            else:
                merged_chunks.append(sorted_chunks[i])
        sorted_chunks = merged_chunks

    return sorted_chunks[0]

#  Main 
def main():
    if len(sys.argv) < 4:
        print("Usage: python parallel_merge_sort_multitype.py input.xlsx output.xlsx column_index")
        return

    in_file = sys.argv[1]
    out_file = sys.argv[2]
    col_index = int(sys.argv[3])

    print("Reading Excel file:", in_file)
    start = time.perf_counter()
    df = pd.read_excel(in_file, engine='openpyxl')
    read_time = time.perf_counter() - start
    print(f"Read {len(df)} rows  (time: {read_time:.3f} s)")

    # Extract numeric column to sort
    try:
        col_to_sort = df.iloc[:, col_index]
    except IndexError:
        print("Error: Column index out of range!")
        return

    if not pd.api.types.is_numeric_dtype(col_to_sort):
        print("Error: Selected column is not numeric! Only numeric sorting supported.")
        return

    numbers = col_to_sort.tolist()

    print(f"Sorting column {col_index} using Parallel Merge Sort ({cpu_count()} cores)...")
    start = time.perf_counter()
    sorted_numbers = parallel_merge_sort(numbers)
    sort_time = time.perf_counter() - start
    print(f"Sorting done (time: {sort_time:.3f} s)")

    # Replace column in original dataframe
    df.iloc[:, col_index] = sorted_numbers

    print("Writing sorted Excel file:", out_file)
    start = time.perf_counter()
    df.to_excel(out_file, index=False, engine='openpyxl')
    write_time = time.perf_counter() - start
    print(f"Wrote output (time: {write_time:.3f} s)")

    total = read_time + sort_time + write_time
    print(f"Total time: {total:.3f} s")

if __name__ == "__main__":
    main()
