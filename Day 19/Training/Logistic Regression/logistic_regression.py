from sklearn.linear_model import LogisticRegression

x = [[1],[2],[3],[4],[5],[6]]
y = [0,0,0,1,1,1]

model=LogisticRegression()
model.fit(x,y)

predict = model.predict([[4.5]])
print("Predication : ", predict[0])