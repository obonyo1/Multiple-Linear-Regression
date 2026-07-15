## Heating Oil Consumption Prediction using Multiple Linear Regression

<div align="center">

### Assignment

<img src="images/question.png" width="800">

</div>

---

### Objective

Develop a **Multiple Linear Regression** model to estimate the amount of heating oil used by a single-family home during January based on:

- Average outside temperature (°F)
- Attic insulation thickness (inches)

---

### Dataset

The dataset contains **15 observations** with three variables.

| Variable | Description |
|----------|-------------|
| Oil | Heating oil used (gallons) |
| Temp | Average January temperature (°F) |
| Insulation | Attic insulation thickness (inches) |

---

### Model Summary

The fitted Ordinary Least Squares regression produced the following key results.

| Metric | Value |
|---------|------:|
| Observations | 15 |
| R² | 0.966 |
| Adjusted R² | 0.960 |
| F-statistic | 168.5 |
| Prob (F-statistic) | 1.65 × 10⁻⁹ |

The model explains approximately 96.6% of the variation in heating oil consumption, indicating an excellent fit for this dataset.

---

### Regression Coefficients

| Variable | Coefficient | Interpretation |
|-----------|------------:|----------------|
| Intercept | 562.151 | Estimated oil consumption when all predictors are zero. |
| Temperature | -5.437 | Every 1°F increase in temperature reduces oil consumption by approximately **5.44 gallons**, holding insulation constant. |
| Insulation | -20.012 | Every additional inch of insulation reduces oil consumption by approximately **20.01 gallons**, holding temperature constant. |

Both predictors are statistically significant (**p < 0.001**).

---

### Preliminary Conclusions

From the regression model:

- Heating oil consumption decreases as outside temperature increases.
- Homes with thicker attic insulation consume less heating oil.
- Temperature has the strongest influence on oil consumption.
- Both predictors are statistically significant and improve prediction accuracy.

---

### Prediction

Using the fitted model:

| Input | Value |
|-------|------:|
| Temperature | 15°F |
| Insulation | 10 inches |

#### Estimated Heating Oil Consumption

**280.48 gallons**

---

### Visualizations

#### Temperature vs Heating Oil Consumption

<div align="center">

<img src="images/temperature_vs_oil.png" width="650">

</div>

Oil consumption generally decreases as outside temperature increases.

---

#### Insulation vs Heating Oil Consumption

<div align="center">

<img src="images/insulation_vs_oil.png" width="650">

</div>

Increasing insulation thickness is associated with lower heating oil consumption.

---
#### Multiple Linear Regression Plane

<div align="center">

<img src="images/regression_plane.png" width="700">

</div>

The regression plane illustrates the combined effect of temperature and insulation on predicted heating oil consumption.

---


### Run

```bash
python multiple_linear_regression.py
```

---