from sklearn.linear_model import LogisticRegression
import pandas as pd
import pickle

#SIMPLE DATA (no kaggle yet)
data = {
    'Age': [18, 22, 25, 30, 35, 40, 45, 50], 
    'Clicked': [1, 1, 1, 1, 0, 0, 0, 0]
}

df = pd.DataFrame(data)

X = df[['Age']]
y = df['Clicked']

model = LogisticRegression()
model.fit(X, y)

pickle.dump(model, open('model.pkl', 'wb'))

print("Model Created!")