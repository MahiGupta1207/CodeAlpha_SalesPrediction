# 📊 Sales Prediction Using Python

A Machine Learning project developed as part of the **CodeAlpha Data Science Internship**, focused on predicting sales based on advertising expenditure across TV, Radio, and Newspaper platforms.

## 🚀 Project Overview

Sales Prediction explores the relationship between advertising investments and product sales using historical data.

This project uses **Linear Regression** to predict sales based on advertising budgets and includes an interactive web application developed using Flask.

## ✨ Features

- Exploratory Data Analysis (EDA)
- Data visualization and correlation analysis
- Linear Regression model training
- Model evaluation using MAE, RMSE, and R² Score
- Interactive sales prediction through Flask
- Responsive and user-friendly web interface

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Flask
- HTML
- CSS

## 📂 Project Structure

```text
CodeAlpha_SalesPrediction/
│
├── screenshots/
│   └── sales-prediction-dashboard.png
│
├── static/
│   └── style.css
│
├── templates/
│   └── index.html
│
├── app.py
├── dataset.csv
├── requirements.txt
├── sales_prediction.py
├── .gitignore
└── README.md
```

> The `venv/` virtual environment is excluded from version control using `.gitignore`.

## 📈 Machine Learning Workflow

1. Load and explore the advertising dataset.
2. Perform exploratory data analysis.
3. Analyze relationships between advertising expenditure and sales.
4. Prepare features and target variables.
5. Split data into training and testing sets.
6. Train a Linear Regression model.
7. Evaluate model performance.
8. Integrate predictions into a Flask web application.

## 📊 Model Performance

| Metric | Result |
|---|---:|
| MAE | 1.461 |
| RMSE | 1.782 |
| R² Score | 0.8994 |

The model achieved an R² score of approximately **89.94%** on the test dataset.

## 🖥️ Application Preview

![Sales Prediction Dashboard](screenshots/sales-prediction-dashboard.png)

The web application allows users to enter advertising budgets for TV, Radio, and Newspaper and generate estimated sales predictions.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/MahiGupta1207/Sales-Prediction-Using-Python.git
```

### 2. Navigate to the project directory

```bash
cd Sales-Prediction-Using-Python
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

Open your browser and visit:

`http://127.0.0.1:5001`

## 🎯 Learning Outcomes

- Understanding supervised machine learning and regression.
- Performing exploratory data analysis.
- Evaluating predictive models.
- Building interactive machine learning applications using Flask.
- Integrating machine learning with frontend interfaces.

## 🔮 Future Enhancements

- Compare multiple regression algorithms.
- Improve model performance through feature engineering.
- Add interactive visualization dashboards.
- Explore advanced regression techniques.

## 👩‍💻 Author

**Mahi Gupta**

Aspiring Data Engineer | Data Science & Machine Learning Enthusiast

---

*Developed as part of the CodeAlpha Data Science Internship.*
