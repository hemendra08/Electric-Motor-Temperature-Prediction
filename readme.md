# Electric Motor Temperature Prediction

This project predicts the **rotor temperature** of a Permanent Magnet Synchronous Motor (PMSM) using machine learning. It includes a Jupyter Notebook for model training and a Flask web app for temperature prediction via a simple HTML form.

---

## 📁 Project Structure

```
ElectricMotorTempPrediction/
├── Dataset.zip                      # Original dataset (CSV inside)
├── model.save                       # Trained ML model
├── transform.save                   # Scaler used during training
├── Rotor Temperature Detection.ipynb # Jupyter Notebook to build the model
├── requirements.txt                # Python dependencies
└── Flask/
    ├── app.py                      # Flask backend
    ├── templates/
    │   ├── home.html
    │   ├── Manual_predict.html
    │   └── Sensor_predict.html
```

---

## 🛠️ Installation Instructions

### 1. Install Python Dependencies Globally

```bash
pip install -r requirements.txt
```

If you don't have a `requirements.txt` file yet, use:

```bash
pip install pandas numpy scikit-learn flask joblib
```

---

## ⚙️ How to Run the Project

### Step 1: Train the Model

1. Open `Rotor Temperature Detection.ipynb` in Jupyter Notebook.
2. Make sure your dataset CSV name inside `Dataset.zip` is correctly used in the code.
3. Run all cells to train the model and generate:
   - `model.save`
   - `transform.save`

### Step 2: Start the Flask App

1. Open terminal or Anaconda Prompt.
2. Navigate to the Flask folder:

```bash
cd Flask
```

3. Run the app:

```bash
python app.py
```

4. Open your browser and go to:

```
http://127.0.0.1:5000/
```

---

## 🧪 Prediction Options

- **Manual Prediction**: Enter values manually in the form (`/manual`)
- **Sensor Prediction**: Placeholder page for future sensor integration (`/sensor`)

---

## 📌 Model Details

- Features used:
  - Ambient temperature
  - Coolant temperature
  - Voltage d-component
  - Voltage q-component
  - Motor speed
  - Current d-component
  - Current q-component
- Algorithms tried: Linear Regression, Random Forest
- Final model: Random Forest (saved as `model.save`)

---

## 🔗 Notes

- Values are normalized; units are not displayed.
- Pages are built simple and fast, as required for NASSCOM SmartBridge submission.

---

✅ **You're ready to submit or demonstrate the project!**

