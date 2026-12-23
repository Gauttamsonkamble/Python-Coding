
import matplotlib.pyplot as plt 

hours = [1,2,3,4,5,6,7,8]

marks = [35,40,50,55,65,70,80,90]

plt.scatter(hours,marks,color="red",marker='*',s=150,alpha=0.7)

plt.title("Study hours Vs Marks")

plt.xlabel("Study hours")
plt.ylabel("Marks")



plt.show()