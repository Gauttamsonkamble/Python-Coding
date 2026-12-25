
import matplotlib.pyplot as plt 

marks = [35,40,45,50,55,
         60,65,70,75,80,
         85,90,95,45,50,
         65,75,85,90,100
         ]

plt.hist(marks,bins=10,color="skyblue",edgecolor="black")

plt.title("Students marks distribution")

plt.xlabel("Marks")

plt.ylabel("Number of students")


plt.show()