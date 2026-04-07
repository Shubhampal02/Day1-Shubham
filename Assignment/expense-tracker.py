expenses = [200, 150, 300, 400, 100, 250, 350]
total =sum(expenses)
print("Total Expense =",total)

avg = total / len(expenses)
print("Average Daily Expense =",avg)

highest = max(expenses)
print("Highest Daily Expense =",highest)

lowest = min(expenses)
print("Lowest Daily Expense =",lowest)


count = 0
for expense in expenses:
    if expense > 250:
        count += 1
print("Number of days with expenses above $250 =", count)

if total > 1500:
   print("saving Needed")

