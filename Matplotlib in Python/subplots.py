
import matplotlib.pyplot as plt 

fig, ax = plt.subplots(2,2)

#first chart
ax[0,0].plot([1,2,3],[10,20,30])

ax[0,0].set_title("Line Chart")


#Second chart
ax[0,1].bar(["A","B","C"],[20,30,40])

ax[0,1].set_title("Bar Chart")

#Third chart
ax[1,0].scatter([1,2,3],[30,20,40])

ax[1,0].set_title("scatter Chart")

#fourth chart
ax[1,1].pie([30,40,30],labels=["A","B","C"])

ax[1,1].set_title("Pie Chart")



plt.tight_layout()

plt.show()