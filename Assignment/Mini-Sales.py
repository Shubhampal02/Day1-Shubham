sales = [1200, 1500, 1100, 1800, 2000, 1700, 1600]
total = sum(sales)
print("Total Weekly Sales =", total)

avg =total /len(sales)
print("Average sales =",avg)

highest = max(sales)
print("Highest Sale Day =", highest)

lowest = min(sales)
print("Lowest Sale Day =", lowest)

count = 0
for sale in sales:
    if sale > 1400:
        count += 1
print("Number of days with sales above $1400 =", count)

if avg > 1700:
    print("Excellent")
elif 1400 < avg < 1700:
    print("Good")
else:
    print("Average")
    