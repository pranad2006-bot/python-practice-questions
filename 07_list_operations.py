marks = [75, 85, 90, 65, 80]

print("Original Marks:", marks)

marks.append(95)
print("After Adding:", marks)

marks.remove(65)
print("After Removing:", marks)

print("Highest Marks:", max(marks))
print("Lowest Marks:", min(marks))
print("Total Marks:", sum(marks))
print("Average:", sum(marks) / len(marks))
