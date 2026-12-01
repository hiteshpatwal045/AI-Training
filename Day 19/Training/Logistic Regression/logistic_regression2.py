from sklearn.linear_model import LogisticRegression

x = [[1],[2],[3],[4],[5],[6]]
y = [0,0,0,1,1,1]

model=LogisticRegression()
model.fit(x,y)

predict = model.predict([[4.5]])
probability = model.predict_proba([[4.5]])

print("Predication : ", predict[0])
print("Probabilitites : ", probability[0])

probability[0][0]
probability[0][1]
print("Probabilities of Fail : ", probability[0][0])
print("Probabilities of Pass : ", probability[0][1])