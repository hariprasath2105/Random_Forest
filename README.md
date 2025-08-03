
# 🌾 Crop Yield Prediction App

A web application built using **Python, Flask, HTML, CSS**, and **Random Forest** that predicts crop yield based on **annual rainfall, fertilizer usage, and pesticide usage**.

---

## 🧠 Overview

This project demonstrates a real-world use case of **Random Forest Regression** in Agriculture and Environmental Science. It uses a cleaned single-dataset approach to predict **crop yield (tonnes per hectare)** based on key environmental factors.

---

## 📂 Project Structure

```
crop-yield-predictor/
│
├── model.py               # Script for training and saving the Random Forest model
├── model.pkl              # Trained and serialized model
├── crop_yield.csv         # Dataset used for training
├── app.py                 # Flask backend app
├── templates/
│   └── index.html         # Frontend HTML form
├── static/
│   └── style.css          # Gradient-style UI
└── README.md              # Project documentation
```

---

## 🧪 Dataset

**File**: `crop_yield.csv`

**Features used**:
- `Annual_Rainfall` (mm)
- `Fertilizer` (kg/ha)
- `Pesticide` (kg/ha)

**Target**:
- `Yield` (tonnes/ha)

---

## 🚀 Features

- Predict crop yield based on 3 environmental inputs.
- Fully interactive web app with a colorful, modern UI.
- Real-time predictions using trained model (`model.pkl`).
- Easy to deploy and customize for other agricultural models.

---

## 🛠 Tech Stack

| Technology     | Use                          |
|----------------|-------------------------------|
| Python         | Core programming              |
| Pandas         | Data handling                 |
| scikit-learn   | ML model building             |
| Flask          | Web application backend       |
| HTML/CSS       | Frontend UI                   |
| NumPy          | Numeric operations            |

---

## 🛠 Installation

### Step 1: Clone the Repository
```bash
git clone https://github.com/your-repo/crop-yield-predictor.git
cd crop-yield-predictor
```

### Step 2: Install Dependencies
```bash
pip install flask pandas scikit-learn numpy
```

### Step 3: Train the Model (if needed)
```bash
python model.py
```

---

## 💡 Usage

Start the Flask web server:
```bash
python app.py
```

Visit `http://127.0.0.1:5000` in your browser.

---

## 📸 Screenshots

### 🖼️ Input Form

**Inputs**:
- Annual Rainfall (e.g., 1200)
- Fertilizer Use (e.g., 80)
- Pesticide Use (e.g., 4.5)

**Output**:
- Predicted Yield (e.g., 2.84 tonnes/ha)

---

## 🙋‍♂️ Author

**Hari Prasath S**  
[GitHub Profile](https://github.com/hariprasath2105)

---
