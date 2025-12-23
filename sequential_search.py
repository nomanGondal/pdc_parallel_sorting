# runner command: python sequential_search.py

import pandas as pd
import time


def sequential_search(database, target):
    t_search_start = time.perf_counter()
    for fp_value, name in database:
        if fp_value == target:
            t_search_end = time.perf_counter()
            return name, (t_search_end - t_search_start)
    t_search_end = time.perf_counter()
    return None, (t_search_end - t_search_start)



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

    print(f"Dataset loaded: {len(DATABASE)} records")

    fingerprint = int(input("Enter fingerprint value: "))

    
    person, search_time = sequential_search(DATABASE, fingerprint)

    TOTAL_END = time.perf_counter()


    print("\n TIMING DETAILS")
    print(f" Dataset loading time      : {t_load_end - t_load_start:.4f} seconds")
    print(f" Dataset conversion time   : {t_convert_end - t_convert_start:.4f} seconds")
    print(f" Sequential search time    : {search_time:.4f} seconds")
    print(f" Total execution time      : {TOTAL_END - TOTAL_START:.4f} seconds")

    if person:
        print(f"\n Verified person name is: {person}")
    else:
        print("\nPerson not exist")
