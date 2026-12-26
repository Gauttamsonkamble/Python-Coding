
import matplotlib.pyplot as plt 

months = [1,2,3,4,5,6]

sales = [10,20,15,30,25,40]

plt.fill_between(months,sales,color="lightblue",alpha=0.6)

plt.plot(months,sales,color="blue")

plt.title("Monthly sales growth")

plt.xlabel("Months")

plt.ylabel("Sales")

plt.legend(title="Sales growth")

plt.show()