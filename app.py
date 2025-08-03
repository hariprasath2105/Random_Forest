from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load model
model = pickle.load(open('model.pkl', 'rb'))

@app.route('/', methods=['GET', 'POST'])
def index():
    prediction = None
    if request.method == 'POST':
        rainfall = float(request.form['rainfall'])
        fertilizer = float(request.form['fertilizer'])
        pesticide = float(request.form['pesticide'])

        input_data = np.array([[rainfall, fertilizer, pesticide]])
        pred = model.predict(input_data)[0]
        prediction = round(pred, 2)
    return render_template('index.html', prediction=prediction)

if __name__ == '__main__':
    app.run(debug=True)
