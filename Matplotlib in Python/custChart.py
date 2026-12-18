
import matplotlib.pyplot as plt 

x = [1,2,3,4,5]

y = [10,20,15,30,25]

plt.plot(x,y,marker ='*',color='red',linestyle='--',linewidth=2,markersize=8)

plt.title("Custmize line chart")

plt.xlabel("X Values")
plt.ylabel("Y values")

plt.grid()

plt.show()

