from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

x = [
    [1],[2],[3],[4],[5],
    [6],[7],[8],[9],[10],
    [11],[12],[13],[14],[15]
]
y = [
    0,0,0,0,0,
    0,0,1,1,1,
    1,1,1,1,1
]


x_train, x_test, y_train, y_test = train_test_split(
    x,  # input
    y,  # Output
    test_size=0.20,  # 20% data for testing
    random_state=42  # same split every time
)

# Step 3. Create logistic Regression Model
model = LogisticRegression()


# Step 4. Train the Model
model.fit(x_train, y_train)

# Step 5. Predict salary for Ttesting Data
y_pred = model.predict(x_test)


print("X Test: ", x_test)
print("Y Test: ", y_test)
print("Prediction : ", y_pred)

new_value = [[8.1]]
print("New value: ", new_value)

prediction = model.predict(new_value)

if prediction[0] == 1:
    print("result : Yes")
else : 
    print("result : No")
