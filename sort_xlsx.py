# Usage: python sort_xlsx.py input.xlsx output_sorted.xlsx

import sys
import pandas as pd
import time


def read_numbers_from_excel(path):
  
    df = pd.read_excel(path, header=None, engine='openpyxl')
  
    vals = df.values.ravel()
    nums = []
    for v in vals:
        if pd.isna(v):
            continue
        try:
           
            nums.append(int(v))
        except:
            
            pass
    return nums

def write_numbers_to_excel(nums, out_path):
   
    out_df = pd.DataFrame({'sorted_numbers': nums})
    out_df.to_excel(out_path, index=False, engine='openpyxl')

def main():
    if len(sys.argv) < 3:
        print("Usage: python sort_xlsx.py input.xlsx output_sorted.xlsx")
        return

    in_file = sys.argv[1]
    out_file = sys.argv[2]

    print("Reading numbers from:", in_file)
    start = time.perf_counter()
    numbers = read_numbers_from_excel(in_file)
    read_time = time.perf_counter() - start
    print(f"Read {len(numbers)} numbers  (time: {read_time:.3f} s)")

    if len(numbers) == 0:
        print("No numeric data found. Exiting.")
        return

    
    print("Sorting sequentially (single core)...")
    start = time.perf_counter()
    sorted_nums = sorted(numbers)
    sort_time = time.perf_counter() - start
    print(f"Sorting done  (time: {sort_time:.3f} s)")

   
    assert all(sorted_nums[i] <= sorted_nums[i+1] for i in range(len(sorted_nums)-1)), "Sort failed!"

    print("Writing sorted numbers to:", out_file)
    start = time.perf_counter()
    write_numbers_to_excel(sorted_nums, out_file)
    write_time = time.perf_counter() - start
    print(f"Wrote output (time: {write_time:.3f} s)")

    total = read_time + sort_time + write_time
    print(f"Total time: {total:.3f} s")

if __name__ == "__main__":
    main()
