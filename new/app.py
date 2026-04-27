from flask import Flask, request, render_template
import pickle

app = Flask(__name__)

model = pickle.load(open('model.pkl', 'rb'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods = ['POST'])
def predict():
    age = int(request.form['age'])
    result = model.predict([[age]])

    if result[0] == 1:
        return "User is likely to click the ad"
    else:
        return "User is NOT likely to click the ad"
    
if __name__ == "__main__":
    app.run(debug=True)