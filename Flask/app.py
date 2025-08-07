from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__)
model = joblib.load('../model.save')
scaler = joblib.load('../transform.save')

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/manual')
def manual():
    return render_template('Manual_predict.html')

@app.route('/sensor')
def sensor():
    return render_template('Sensor_predict.html')

@app.route('/predict_manual', methods=['POST'])
def predict_manual():
    try:
        inputs = [
            float(request.form['ambient']),
            float(request.form['coolant']),
            float(request.form['u_d']),
            float(request.form['u_q']),
            float(request.form['motor_speed']),
            float(request.form['i_d']),
            float(request.form['i_q'])
        ]
        scaled_inputs = scaler.transform([inputs])
        prediction = model.predict(scaled_inputs)[0]
        return render_template('Manual_predict.html', prediction=round(prediction, 2))
    except:
        return "Error in input or prediction"

if __name__ == '__main__':
    app.run(debug=True)
