import matplotlib.pyplot as plt

#SAME DATA used in model
ages = [18, 22, 25, 30, 35, 40, 45, 50]
clicks = [1, 1, 1, 1, 0, 0, 0, 0]

plt.scatter(ages, clicks)

plt.xlabel("Age")
plt.ylabel("Ad Click (1 = Yes, 0 = No)")
plt.title('Ad Click Prediction Data')

plt.savefig("chart.png")

print("Chart created!")