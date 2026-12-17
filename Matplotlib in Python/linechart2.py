
import matplotlib.pyplot as plt 

month = ['jan','feb','mar','apr','may']

sales = [10000,15000,20000,25000,30000]

plt.plot(month,sales,marker='o')

plt.title("Monthly sales Report")
plt.xlabel("Months")
plt.ylabel("Sales in Rupees")

plt.show()