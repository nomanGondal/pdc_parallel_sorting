# Usage: python merge_sort_multitype.py input.xlsx output.xlsx column_index
# column_index starts from 0 (0=first column, 1=second column,...)

import sys
import pandas as pd
import time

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

# Main
def main():
    if len(sys.argv) < 4:
        print("Usage: python merge_sort_multitype.py input.xlsx output.xlsx column_index")
        return

    in_file = sys.argv[1]
    out_file = sys.argv[2]
    col_index = int(sys.argv[3])

    print("Reading Excel file:", in_file)
    start = time.perf_counter()
    df = pd.read_excel(in_file, engine='openpyxl')
    read_time = time.perf_counter() - start
    print(f"Read {len(df)} rows  (time: {read_time:.3f} s)")

    # Extract the column to sort
    try:
        col_to_sort = df.iloc[:, col_index]
    except IndexError:
        print("Error: Column index out of range!")
        return

    # Check numeric
    if not pd.api.types.is_numeric_dtype(col_to_sort):
        print("Error: Selected column is not numeric! Merge Sort supports numeric sorting only.")
        return

    numbers = col_to_sort.tolist()

    print("Sorting using Merge Sort (single core)...")
    start = time.perf_counter()
    sorted_numbers = merge_sort(numbers)
    sort_time = time.perf_counter() - start
    print(f"Sorting done (time: {sort_time:.3f} s)")

    # Replace the column in original dataframe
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
