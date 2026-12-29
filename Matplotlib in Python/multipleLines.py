
import matplotlib.pyplot as plt 

months = ["Jan","Feb","March","Apr","May"]

company_A = [100,150,130,200,250]

company_B = [80,120,160,180,220]

plt.plot(months,company_A,label="Comany A",marker="o")

plt.plot(months,company_B,label="Comany B",marker="s")

plt.title("Company Sales Comparison")

plt.xlabel("Months")

plt.ylabel("Sales")

plt.legend()

plt.grid(True)

plt.show()