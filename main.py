import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D


# Load Titanic dataset from seaborn
titanic = sns.load_dataset('titanic')

# Group by class and survival
data = titanic.groupby(['class', 'survived']).size().reset_index(name="count")

# Convert class to numeric for 3D plotting
data["class_num"] = data["class"].astype('category').cat.codes

# Plot 3D bar chart
fig = plt.figure(figsize=(8,6))
ax = fig.add_subplot(111, projection='3d')

x = data["class_num"]
y = data["survived"]
z = [0]*len(data)
dx = dy = 0.4
dz = data["count"]

ax.bar3d(x, y, z, dx, dy, dz, shade=True)

ax.set_xticks([0, 1, 2])
ax.set_yticklabels(['First', 'Second', 'Third'])
ax.set_xlabel('Passenger Class')

ax.set_ylabel([0, 1])
ax.set_yticklabels(["Not Survived", "Survived"])
ax.set_ylabel("Survival Status")

ax.set_zlabel('Passenger Count')
ax.set_title('Titanic Survival by Class (3D)')
plt.show()