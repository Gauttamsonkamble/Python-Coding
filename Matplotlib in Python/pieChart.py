
import matplotlib.pyplot as plt

departments = ["IT","HR","Sales","Finance"]

employees = [40,25,20,15]

plt.pie(employees,labels=departments,autopct="%1.1f%%",startangle=90,explode=(0.1,0,0,0),)

plt.title("Empolyee Distribution")


plt.show()