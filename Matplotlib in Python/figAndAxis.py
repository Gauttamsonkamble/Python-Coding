
import matplotlib.pyplot as plt 

fig,ax = plt.subplots()

x = [1,2,3,4,5]

y = [10,20,15,30,25]

ax.plot(x,y)

ax.set_title("My First Chart")

ax.set_xlabel("X Values")
ax.set_ylabel("Y Values")

plt.grid()

plt.show()