'''import matplotlib.pyplot as plt
subject=['python','c++','discrate']
mark=[90,67,45]
plt.bar(subject,mark)
plt.xlabel("subject")
plt.ylabel("mark")
plt.title("student record")
plt.show()'''
import matplotlib.pyplot as plt
# Data
students = [30, 25, 20, 15, 10]
# Labelss
names = ["Python", "Java", "C++", "SQL", "HTML"]
# Create pie chart
plt.pie(students, labels=names, autopct='%1.1f%%')
# Add title
plt.title("Student Programming Preferences")
# Display chart
plt.show()