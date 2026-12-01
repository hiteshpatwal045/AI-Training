from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

X = [[2], [5], [8]]
y = [30000, 60000, 90000]

model = LinearRegression()
model.fit(X, y)

print("Coefficient:", model.coef_[0])
print("Intercept:", model.intercept_)

prediction = model.predict([[7]])
print("Predicted Salary:", prediction[0])

predicted_y = model.predict(X)

plt.scatter(X, y)
plt.plot(X, predicted_y)
plt.scatter(7, prediction[0])

plt.xlabel("Experience (Years)")
plt.ylabel("Salary")
plt.title("Experience vs Salary - Linear Regression")

plt.show()
