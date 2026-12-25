
import matplotlib.pyplot as plt 

marks = [35,40,45,50,55,60,65,70,75,80,95,100,150]

plt.boxplot(marks)

plt.title("Students Marks Distribution")

plt.ylabel("Marks")

plt.grid(True)


plt.show()