
import matplotlib.pyplot as plt 

students = ["Rahul","Amit","Priya","Sneha","Karan"]

marks = [75,85,90,65,95]

plt.bar(students,marks,color='skyblue',width=0.5)

plt.title("Students mark comparison")

plt.xlabel("Students")
plt.ylabel("Marks")

plt.show()