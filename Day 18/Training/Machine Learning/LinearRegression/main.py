from sklearn.linear_model import LinearRegression

X = [[1], [2], [3], [4], [5]]
Y = [30000, 42000, 55000, 80000, 90000]
model = LinearRegression()
model.fit(X, Y)
print("Coefficient: ", model.coef_[0])
print("Intercept: ", model.intercept_)
prediction = model.predict([[6]])
print("Predicted Salary: ", prediction[0])
