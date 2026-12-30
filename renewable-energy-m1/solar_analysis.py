import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

#read dataset
data = pd.read_csv("solar_data.csv")

#display data
print(data)

#avg solar power
average = np.mean(data["power"])

#max solar power
maximum = np.max(data["power"])

print("average power:", average, "kw")
print("Maximum power:", maximum, "kW")

#plot


plt.scatter(data["irradiance"], data["power"])
plt.title("Irradiance vs Power generated")
plt.xlabel("Irradiance")
plt.ylabel("Power generated")
plt.grid()
plt.show()


