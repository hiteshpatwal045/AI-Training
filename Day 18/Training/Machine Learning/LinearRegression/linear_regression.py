import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# step 1 Create dataset
# ========================
X = [
    [1], [2], [3], [4], [5],
    [6], [7], [8], [9], [10],
    [11], [12], [13], [14], [15]
]

# data is intentionally not perfectly linear
Y = [
    30000, 35000, 43000, 50000, 62000,
    60000, 78000, 85000, 93000, 105000,
    112000, 125000, 130000, 145000, 155000
]


# Step 2. Split dataset into training and testing

X_train, X_test, Y_train, Y_test = train_test_split(
    X,  # input
    Y,  # Output
    test_size=0.20,  # 20% data for testing
    random_state=42  # same split every time
)

# Step 3. Create Linear Regression Model
model = LinearRegression()


# Step 4. Train the Model
model.fit(X_train, Y_train)

# Step 5. Predict salary for Ttesting Data

y_pred = model.predict(X_test)


# Step 6. Display Actual vs Predicted
print("Testing Experience : ", X_test)
print("Actual Salary : ", Y_test)
print("Predicted Salary : ", y_pred)


# Step 7. Model Evaluation only for linear regression model

# MAE Mean Absolute Error
mae = mean_absolute_error(Y_test, y_pred)

# MSE Mean squared Error
mse = mean_squared_error(Y_test, y_pred)

# RMSE Root Mean Squared Error
rmse = np.sqrt(mse)

# R-squared
r2 = r2_score(Y_test, y_pred)

print("\n------- Model Evaluation -------")
print("MAE :", mae)
print("MSE :", mse)
print("RMSE :", rmse)
print("R² :", r2)

# STEP 8: Display Regression Equation
# -----------------------------------

print("\nCoefficient :", model.coef_[0])
print("Intercept   :", model.intercept_)

print(
    "Regression Equation: Salary =",
    model.intercept_,
    "+",
    model.coef_[0],
    "* Experience"
)


# -----------------------------------
# STEP 9: Hardcoded Prediction
# -----------------------------------

experience = 16

predicted_salary = model.predict([[experience]])

print("\n----- New Employee Prediction -----")

print("Experience      :", experience, "Years")
print("Predicted Salary:", predicted_salary[0])


# -----------------------------------
# STEP 10: Create Regression Line for Graph
# -----------------------------------

# Predict salary for every experience value
line = model.predict(X)


# -----------------------------------
# STEP 11: Create Graph
# -----------------------------------

# Plot actual salary data
plt.scatter(X, Y, label="Actual Salary")

# Plot Linear Regression line
plt.plot(X, line, label="Regression Line")

# Plot hardcoded prediction
plt.scatter(
    [experience],
    predicted_salary,
    s=150,
    label="16 Years Prediction"
)

# Graph title
plt.title("Experience vs Salary - Linear Regression")

# X-axis
plt.xlabel("Years of Experience")

# Y-axis
plt.ylabel("Salary")

# Display legend
plt.legend()

# Display grid
plt.grid()

# Display graph
plt.show()
