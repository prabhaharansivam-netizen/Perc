print("Enter the marks obtained by you in 4 subjects:")
English = int(input("English:"))
Math = int(input("Math:"))
Science = int(input("Science:"))
Social_Studies = int(input("Social Studies:"))

sum = English + Math+ Science + Social_Studies
print("Your total score in your exams is", sum)

perc = (sum/400)*100

print(end="Percentage Mark :")
print(perc)