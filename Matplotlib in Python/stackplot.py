
import matplotlib.pyplot as plt 

months = [1,2,3,4,5]

product_a = [10,20,15,25,30]

product_b = [15,10,20,15,25]

product_c = [5,10,15,20,20]

plt.stackplot(months,product_a,product_b,product_c,labels=["Product A","Product B","Product C"])

plt.title("Product Wise sales")

plt.xlabel("Months")
plt.ylabel("Sales")

plt.legend(loc="upper left")

plt.show()