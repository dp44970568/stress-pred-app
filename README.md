# stress-pred-app
**Stress Prediction Web Application** is a machine learning–based system developed using **Python, Flask, HTML, and CSS**. It analyzes lifestyle and health factors such as **age, sleep hours, study hours, heart rate, screen time, and workload** from a **CSV dataset** to predict an individual’s **stress level** through a simple web interface..


# Stress Prediction Web Application

## Overview

The Stress Prediction Web Application is a machine learning-based system that predicts the stress level of an individual based on various lifestyle and health parameters. The application is developed using Python with the Flask framework and provides a simple web interface built with HTML and CSS.

The system analyzes multiple factors such as sleep duration, workload, heart rate, screen time, diet calories, and daily steps to determine whether a person is experiencing stress and classify the stress stage.

This project demonstrates the implementation of a complete machine learning pipeline including data preprocessing, model training, evaluation, and deployment as a web application.

---

## Features

- Predicts stress level using machine learning
- User-friendly web interface
- Real-time stress prediction
- Dataset-based training using CSV files
- Data preprocessing and feature scaling
- Visualization support for feature importance
- Model accuracy display

---

## Technologies Used

### Programming Languages
- Python
- HTML
- CSS

### Libraries and Frameworks
- Flask
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn

---

## Dataset Description

The model is trained using a dataset stored in CSV format. The dataset contains multiple columns representing lifestyle and health indicators.

### Dataset Features

| Feature | Description |
|------|------|
| Age | Age of the individual |
| Gender | Gender of the person |
| Sleep Hours | Average sleep per day |
| Study Hours | Daily study time |
| Steps | Number of daily steps |
| Workload | Work pressure level |
| Screen Time | Time spent on screens |
| Heart Rate | Heart rate in beats per minute |
| Diet Calories | Daily calorie intake |
| Health Issues | Existing health problems |
| Stress Stage | Target variable representing stress level |

### Stress Categories
- Normal
- Mild
- Moderate
- Severe

---

## Project Structure

```
stress_prediction_project/
│
├── dataset/
│   └── stress_dataset.csv
│
├── model/
│   └── stress_model.pkl
│
├── static/
│   └── style.css
│
├── templates/
│   └── index.html
│
├── app.py
├── train_model.py
└── README.md
```

---

## How It Works

1. The dataset is loaded from a CSV file.
2. Data preprocessing is performed including:
   - Handling missing values
   - Encoding categorical variables
   - Feature scaling
3. The dataset is split into training and testing sets.
4. A machine learning model (Logistic Regression / Random Forest) is trained.
5. The trained model is saved using `pickle`.
6. Flask loads the trained model.
7. Users input their data through a web form.
8. The model predicts the stress level and displays the result on the web page.

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/stress-prediction-app.git
```

### 2. Install Dependencies

```bash
pip install flask pandas numpy scikit-learn matplotlib seaborn
```

### 3. Run the Application

```bash
python app.py
```

### 4. Open Browser

```
http://127.0.0.1:5000
```

---

## Machine Learning Model

The project uses supervised learning algorithms for classification.

Possible models used:

- Logistic Regression
- Random Forest Classifier
- Decision Tree

### Evaluation Metrics

- Accuracy Score
- Confusion Matrix
- Classification Report

---

## Future Improvements

- Deploy the application on cloud platforms such as Render or Heroku
- Add graphical visualization of stress factors
- Integrate real-time health monitoring
- Build a mobile application version
- Improve model accuracy using deep learning

---

## Author

Dipika Singh

Machine Learning Enthusiast | Aspiring Game Developer

---

## License

This project is open-source and available for educational and research purposes.
