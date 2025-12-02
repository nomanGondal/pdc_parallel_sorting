import pandas as pd
import time
from multiprocessing import Pool, cpu_count
import matplotlib.pyplot as plt

# ---------- Merge Sort ----------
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

# ---------- Multiprocessing Merge Sort ----------
def parallel_merge_sort(arr):
    n_cores = 4
    size = len(arr)
    chunk_size = (size + n_cores - 1) // n_cores
    chunks = [arr[i*chunk_size:(i+1)*chunk_size] for i in range(n_cores)]
    with Pool(processes=n_cores) as pool:
        sorted_chunks = pool.map(merge_sort, chunks)
    while len(sorted_chunks) > 1:
        merged_chunks = []
        for i in range(0, len(sorted_chunks), 2):
            if i+1 < len(sorted_chunks):
                merged_chunks.append(merge(sorted_chunks[i], sorted_chunks[i+1]))
            else:
                merged_chunks.append(sorted_chunks[i])
        sorted_chunks = merged_chunks
    return sorted_chunks[0]

# ---------- Main ----------
df = pd.read_excel("dataset_pure.xlsx", engine='openpyxl')
numbers = df.iloc[:,1].tolist()

times = {}

# Sequential
start = time.perf_counter()
sorted_seq = merge_sort(numbers)
times['Sequential'] = time.perf_counter() - start

# Multiprocessing
start = time.perf_counter()
sorted_mp = parallel_merge_sort(numbers)
times['Multiprocessing (4 cores)'] = time.perf_counter() - start

# Plot
plt.bar(times.keys(), times.values(), color=['skyblue','orange'])
plt.ylabel("Time (s)")
plt.title("Sorting Speed Comparison")
for i, v in enumerate(times.values()):
    plt.text(i, v + 0.1, f"{v:.2f}", ha='center')
plt.show()
