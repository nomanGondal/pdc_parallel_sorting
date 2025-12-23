import pandas as pd
import random


input_file = "unsorted.xlsx"
output_file = "fingerprints_with_names.xlsx"

df = pd.read_excel(input_file)

names = [
    "Ali", "Ahmed", "Hassan", "Hussain", "Usman",
    "Bilal", "Zain", "Hamza", "Umer", "Adeel",
    "Sara", "Ayesha", "Fatima", "Zainab", "Maryam",
    "Hira", "Iqra", "Noor", "Sana", "Laiba",
    "Noman", "Saad", "Taha", "Arham", "Anas"
]


df["Person_Name"] = [random.choice(names) for _ in range(len(df))]


df.to_excel(output_file, index=False)

print(" Random names added successfully!")
