
import matplotlib.pyplot as plt 
import numpy as np 

marks = np.array([
    [80,90,70],
    [60,75,85],
    [90,95,88]
])

students = ["Rahul","Amit","Priya","Sneha","Raj"]

plt.imshow(marks,cmap="viridis")



plt.colorbar(label="Marks")

plt.title("Students Marks Heatmap")

plt.xlabel("Subject")
plt.ylabel("Students")

plt.grid()

plt.show()