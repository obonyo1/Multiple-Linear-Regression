import pandas as pd
import statsmodels.api as sm
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import numpy as np
import os

#images folder
os.makedirs("images", exist_ok=True)

#data
data = {
    "Oil": [
        275.3, 363.8, 164.3, 40.8, 94.3,
        230.9, 366.7, 300.6, 237.8, 121.4,
        31.4, 203.5, 441.1, 323.0, 52.5
    ],

    "Temp": [
        40, 27, 40, 73, 64,
        34, 9, 8, 23, 63,
        65, 41, 21, 38, 58
    ],

    "Insulation": [
        3, 3, 10, 6, 6,
        6, 6, 10, 10, 3,
        10, 6, 3, 3, 10
    ]
}

#dataframe
df = pd.DataFrame(data)

#independent variables
X = df[["Temp", "Insulation"]]
X = sm.add_constant(X)
#dependent variable
y = df["Oil"]

#fit model
model = sm.OLS(y, X).fit()
#print regression summary
print(model.summary())

#predict new house
new_house = pd.DataFrame({
    "const": [1],
    "Temp": [15],
    "Insulation": [10]
})

prediction = model.predict(new_house)

print("\nPrediction")
print(f"Temperature : 15°F")
print(f"Insulation  : 10 inches")
print(f"Estimated Oil Consumption : {prediction.iloc[0]:.2f} gallons")

#temp vs oil
plt.figure(figsize=(7,5))
plt.scatter(df["Temp"], df["Oil"], color="royalblue")
plt.xlabel("Temperature (°F)")
plt.ylabel("Oil Consumption (Gallons)")
plt.title("Temperature vs Heating Oil Consumption")
plt.grid(True)

plt.savefig(
    "images/temperature_vs_oil.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()

#insulation vs oil
plt.figure(figsize=(7,5))
plt.scatter(df["Insulation"], df["Oil"], color="darkgreen")
plt.xlabel("Insulation (inches)")
plt.ylabel("Oil Consumption (Gallons)")
plt.title("Insulation vs Heating Oil Consumption")
plt.grid(True)

plt.savefig(
    "images/insulation_vs_oil.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()

#regression plane
fig = plt.figure(figsize=(10,7))
ax = fig.add_subplot(111, projection="3d")
ax.scatter(
    df["Temp"],
    df["Insulation"],
    df["Oil"],
    color="red",
    s=50
)

temp_range = np.linspace(df["Temp"].min(), df["Temp"].max(), 30)
ins_range = np.linspace(df["Insulation"].min(), df["Insulation"].max(), 30)
temp_grid, ins_grid = np.meshgrid(temp_range, ins_range)

oil_pred = (
    model.params["const"]
    + model.params["Temp"] * temp_grid
    + model.params["Insulation"] * ins_grid
)

ax.plot_surface(
    temp_grid,
    ins_grid,
    oil_pred,
    alpha=0.5,
    cmap="viridis"
)

ax.set_xlabel("Temperature (°F)")
ax.set_ylabel("Insulation (inches)")
ax.set_zlabel("Oil (Gallons)")
ax.set_title("Multiple Linear Regression Plane")
plt.savefig(
    "images/regression_plane.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()