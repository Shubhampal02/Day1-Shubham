attendance = [1, 1, 0, 1, 0, 1, 1, 1, 0, 1]
#where 1=present and 0=absent

count = sum(1 for day in attendance if day ==1)
print("Total Days Present =", count)

attend_count = sum(1 for day in attendance if day ==0)
print("Total Days Absent =", attend_count)

percentage = (count / len(attendance)) * 100
print("Attendance Percentage =", percentage, "%")

if percentage  >= 75:
    print("Eligible")
else:
    print("Not Eligible")

current_streak = 0
longest_streak = 0 
for day in attendance:
    if day == 1:
        current_streak += 1
        if current_streak > longest_streak:
            longest_streak = current_streak
    else:
        current_streak = 0  

print("Check Longest Present Streak =", longest_streak)