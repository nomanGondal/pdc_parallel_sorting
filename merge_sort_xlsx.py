# Usage: python merge_sort_xlsx.py unsorted.xlsx sorted_output.xlsx

import sys
import pandas as pd
import time

# Merge Sort Algorithm 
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
    # Merge the two sorted lists
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    # Append remaining elements
    result.extend(left[i:])
    result.extend(right[j:])
    return result

#  Read Excel 
def read_numbers_from_excel(path):
    df = pd.read_excel(path, header=None, engine='openpyxl')
    nums = df[0].dropna().astype(int).tolist()  # only first column
    return nums

# Write Excel 
def write_numbers_to_excel(nums, out_path):
    out_df = pd.DataFrame({'sorted_numbers': nums})
    out_df.to_excel(out_path, index=False, engine='openpyxl')

# Main 
def main():
    if len(sys.argv) < 3:
        print("Usage: python merge_sort_xlsx.py input.xlsx output.xlsx")
        return

    in_file = sys.argv[1]
    out_file = sys.argv[2]

    print("Reading numbers from:", in_file)
    start = time.perf_counter()
    numbers = read_numbers_from_excel(in_file)
    read_time = time.perf_counter() - start
    print(f"Read {len(numbers)} numbers (time: {read_time:.3f} s)")

    print("Sorting using Merge Sort (single core)...")
    start = time.perf_counter()
    sorted_nums = merge_sort(numbers)
    sort_time = time.perf_counter() - start
    print(f"Sorting done (time: {sort_time:.3f} s)")

    print("Writing sorted numbers to:", out_file)
    start = time.perf_counter()
    write_numbers_to_excel(sorted_nums, out_file)
    write_time = time.perf_counter() - start
    print(f"Wrote output (time: {write_time:.3f} s)")

    total = read_time + sort_time + write_time
    print(f"Total time: {total:.3f} s")

if __name__ == "__main__":
    main()
