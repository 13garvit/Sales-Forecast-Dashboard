# 📈 Sales Forecasting & Business Intelligence Dashboard

An interactive, machine learning-powered dashboard designed to analyze historical sales performance, visualize revenue trends, and forecast future sales using Python and Linear Regression.

Built with **Streamlit, Pandas, NumPy, Plotly, and Scikit-learn**, this project transforms historical sales data into actionable business insights through interactive visualizations and predictive analytics.

---

## 🚀 Project Overview

The Sales Forecasting Dashboard provides a centralized view of business sales performance and future revenue projections.

It processes historical daily sales data, aggregates it into monthly revenue figures, and applies a Linear Regression model to estimate sales for the next 12 months.

The dashboard combines historical analysis, predictive modeling, KPI monitoring, and downloadable reports in one interactive application.

## ✨ Key Features

### 1. Business KPI Monitoring
- **Total Revenue:** Cumulative revenue across the observed period.
- **Average Monthly Revenue:** Average revenue generated per month.
- **Highest Monthly Revenue:** Identifies the strongest revenue-generating month.
- **Next Month Forecast:** Displays the predicted revenue for the upcoming month.

### 2. Historical Sales Analysis
- Aggregates daily sales into monthly revenue.
- Visualizes historical revenue trends.
- Helps identify overall sales growth and performance patterns.

### 3. Machine Learning-Based Forecasting
- Implements a Linear Regression model using Scikit-learn.
- Uses sequential monthly time indices to model the historical revenue trend.
- Generates revenue predictions for the next 12 months.
- Displays future projections through interactive charts.

### 4. Interactive Dashboard
- Built using Streamlit.
- Interactive Plotly visualizations.
- Sidebar controls to show or hide forecast charts and forecast tables.
- Organized KPI cards and business insights.

### 5. Forecast Export
- Displays predicted revenue in a structured table.
- Allows users to download future sales projections as a CSV file.

### 6. Automated Business Insights
- Calculates revenue growth across the observed period.
- Highlights average monthly revenue.
- Provides an overview of the upcoming month's predicted revenue.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive dashboard development |
| Pandas | Data processing and aggregation |
| NumPy | Numerical operations |
| Scikit-learn | Linear Regression forecasting model |
| Plotly | Interactive data visualizations |

---

## 🧠 Forecasting Methodology

The project follows a simple time-series trend forecasting workflow:

1. **Data Loading:** Loads historical sales data from the CSV dataset.
2. **Data Aggregation:** Groups daily sales by date and calculates total monthly revenue.
3. **Data Preparation:** Converts dates into datetime format and removes the incomplete final month.
4. **Feature Engineering:** Creates a sequential monthly index to represent time.
5. **Model Training:** Trains a Linear Regression model using the monthly index as the input feature and revenue as the target variable.
6. **Prediction:** Extrapolates the learned trend to generate predictions for the next 12 months.
7. **Visualization:** Displays historical performance and future revenue projections through the dashboard.

**Note:** This implementation uses a linear trend model as a forecasting baseline. It does not explicitly model seasonality, holidays, or external business factors.

---

## 📊 Dashboard Preview

Add your dashboard screenshots to a folder named `screenshots/` in the repository.

Suggested screenshots:

- Dashboard overview
- Historical monthly sales trend
- 12-month revenue forecast
- Forecast data table and business insights

---

## 📂 Project Structure

```text
Sales-Forecast-Dashboard/
│
├── app.py
│
├── data/
│   └── train.csv
│
├── notebooks/
│   └── Exploratory analysis notebooks
│
├── screenshots/
│   └── Dashboard screenshots
│
├── requirements.txt
├── README.md
└── .gitignore
```

**Note:** The training dataset and virtual environment are excluded from GitHub to keep the repository lightweight.

---

## ⚙️ Installation & Setup

Follow these steps to run the project locally.

### 1. Clone the repository

```bash
git clone https://github.com/13garvit/Sales-Forecast-Dashboard.git
```

### 2. Navigate to the project directory

```bash
cd Sales-Forecast-Dashboard
```

### 3. Create a virtual environment

```bash
python3 -m venv venv
```

### 4. Activate the virtual environment

**macOS / Linux:**

```bash
source venv/bin/activate
```

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Download the dataset

The project uses the **Store Sales – Time Series Forecasting** dataset from Kaggle.

Dataset source:

https://www.kaggle.com/competitions/store-sales-time-series-forecasting/data

Download `train.csv` and place it inside the `data/` directory.

The expected location is:

```text
data/train.csv
```

The application requires the dataset to contain at least the following columns:

- `date`
- `sales`

### 7. Run the dashboard

```bash
streamlit run app.py
```

Open the following URL in your browser:

```text
http://localhost:8501
```

---

## 🎯 Project Objectives

- Apply machine learning techniques to real-world sales data.
- Understand historical revenue patterns and trends.
- Build a predictive model for future sales estimation.
- Develop an interactive business intelligence dashboard.
- Convert raw data into meaningful business insights.
- Present forecasting results in an accessible and downloadable format.

---

## 🔮 Future Enhancements

- Incorporate advanced forecasting models such as ARIMA and Prophet.
- Introduce seasonality and holiday-based forecasting.
- Add store-wise and product-wise sales analysis.
- Include model evaluation metrics such as MAE, RMSE, and MAPE.
- Enable dynamic date-range filtering.
- Deploy the dashboard for public access.

---

## 👨‍💻 Author

**Garvit Anand**

GitHub: https://github.com/13garvit

---

*Developed as a Machine Learning and Business Intelligence project, combining predictive analytics with interactive data visualization.*
