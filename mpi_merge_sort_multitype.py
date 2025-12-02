from mpi4py import MPI
import pandas as pd
import numpy as np
import sys
import time

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()  # number of processes

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr)//2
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

# Master process
if rank == 0:
    if len(sys.argv) < 4:
        print("Usage: mpiexec -n <num_processes> python mpi_merge_sort_multitype.py input.xlsx output.xlsx column_index")
        sys.exit()

    in_file = sys.argv[1]
    out_file = sys.argv[2]
    col_index = int(sys.argv[3])

    print("Reading Excel file:", in_file)
    start = time.perf_counter()
    df = pd.read_excel(in_file, engine='openpyxl')
    read_time = time.perf_counter() - start
    print(f"Read {len(df)} rows (time: {read_time:.3f} s)")

    col_to_sort = df.iloc[:, col_index]
    if not pd.api.types.is_numeric_dtype(col_to_sort):
        print("Error: Column is not numeric!")
        sys.exit()
    
    numbers = col_to_sort.tolist()

    # Split data for processes
    chunks = np.array_split(numbers, size)
else:
    chunks = None

# Scatter chunks to all processes
chunk = comm.scatter(chunks, root=0)

# Each process sorts its chunk sequentially
sorted_chunk = merge_sort(chunk.tolist())

# Gather sorted chunks back to master
gathered_chunks = comm.gather(sorted_chunk, root=0)

# Master merges all sorted chunks
if rank == 0:
    while len(gathered_chunks) > 1:
        merged = []
        for i in range(0, len(gathered_chunks), 2):
            if i+1 < len(gathered_chunks):
                merged.append(merge(gathered_chunks[i], gathered_chunks[i+1]))
            else:
                merged.append(gathered_chunks[i])
        gathered_chunks = merged
    sorted_numbers = gathered_chunks[0]

    # Replace column in dataframe and write
    df.iloc[:, col_index] = sorted_numbers
    print("Writing sorted Excel file:", out_file)
    start = time.perf_counter()
    df.to_excel(out_file, index=False, engine='openpyxl')
    write_time = time.perf_counter() - start
    print(f"Wrote output (time: {write_time:.3f} s)")
    print(f"Total time: {read_time + write_time:.3f} s")
