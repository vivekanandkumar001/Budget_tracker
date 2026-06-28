# Generated from: Budget_tracker_Cli.ipynb
# Converted at: 2026-06-28T06:26:42.448Z
# Next step (optional): refactor into modules & generate tests with RunCell
# Quick start: pip install runcell

import numpy as np
import pandas as pd 
df = pd.read_csv('expenses.csv')

Category= input('Category')
Item_Name = input('Item name')
Amount= float(input('Amount'))

new_row = {'Category': Category , 'Item_Name':Item_Name , 'Amount': Amount}
df = pd.concat([df , pd.DataFrame([new_row])] , ignore_index = True)
df.to_csv('expenses.csv', index = False)

category_totals = df.groupby('Category')['Amount'].sum()
print("\n=== Category Wise ===")
for cat, total in category_totals.items():
    print(f"  {cat:<12}: ₹{total:.2f}")

Expenses = df['Amount'].sum()
Total_Budget = float( input("Enter Total Monthly Budget" ))
Remaining_Amount = Total_Budget - Expenses

print("─" * 30)
print(f"Budget       : ₹{Total_Budget}")
print(f"Total Spent  : ₹{Expenses:.2f}")
print(f"Remaining    : ₹{Remaining_Amount:.2f}")