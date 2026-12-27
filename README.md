# Product Demand Prediction

A Machine Learning-based web application developed using **Python and Flask** to predict product demand using historical sales data and various business-related factors.

The application provides an interactive dashboard, data analysis, visualizations, model performance comparisons, and product demand predictions using a trained Machine Learning model.

## 📌 Project Overview

Product Demand Prediction is a Data Science and Machine Learning project designed to analyze historical sales data and estimate future product demand.

The project integrates a trained Machine Learning model with a Flask web application, allowing users to explore sales data and generate demand predictions through a user-friendly interface.

## ✨ Features

- **Dashboard:** Provides an overview of the sales dataset and key statistics.
- **Data Analysis:** Explore historical sales data and identify useful patterns.
- **Data Visualization:** Interactive charts for understanding sales trends and distributions.
- **Demand Prediction:** Predict product demand using a trained Machine Learning model.
- **Model Performance:** View and compare saved model evaluation results.
- **Web Interface:** User-friendly interface built with Flask, HTML, CSS, and JavaScript.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Flask | Backend web framework |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computing |
| Scikit-learn | Machine Learning |
| Joblib | Model serialization and loading |
| HTML5 | Webpage structure |
| CSS3 | Styling and layout |
| JavaScript | Interactive functionality |
| Chart.js | Data visualization |

## 📂 Project Structure

```text
Product-Demand-Prediction-Flask/
│
├── app.py
├── requirements.txt
├── README.md
│
├── data/
│   └── sales_data.csv
│
├── models/
│   └── product_demand_model.pkl
│
├── results/
│   └── model_comparison.csv
│
├── templates/
│   ├── base.html
│   ├── dashboard.html
│   ├── analysis.html
│   ├── prediction.html
│   ├── model_performance.html
│   ├── about.html
│   └── 404.html
│
└── static/
    ├── css/
    │   └── style.css
    └── js/
        └── main.js
```

## ⚙️ Installation and Setup

Follow these steps to download and run the project on your local machine.

### Prerequisites

- Python 3.10 or later
- pip (Python package installer)
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/product-demand-prediction.git
```

### 2. Navigate to the Project Directory

```bash
cd product-demand-prediction
```

### 3. Install Required Libraries

Install all the required Python libraries using:

```bash
python -m pip install -r requirements.txt
```

### 4. Run the Flask Application

Start the application using:

```bash
python app.py
```

### 5. Open the Application

Once the Flask server starts, open your web browser and visit:

```text
http://127.0.0.1:5000
```

The Product Demand Prediction application will be available locally.

**Note:** A Python virtual environment is optional but recommended to keep project dependencies isolated.

## 🤖 Machine Learning Model

The application uses a pre-trained Machine Learning model stored in the `models/` directory.

- The trained model is loaded using Joblib.
- The model processes user-provided input features.
- Predictions are generated through the Flask application.
- Model evaluation results are displayed using the saved comparison data.

The application uses the existing trained model and does not retrain it when the Flask server starts.

**Compatibility Note:** The saved model was created using Scikit-learn 1.9.1. Installing the compatible version is recommended to avoid model-loading issues.

## 📊 Dataset

The project uses historical product sales data stored in:

`data/sales_data.csv`

The prediction interface includes business-related input features such as:

- Store ID
- Product ID
- Category
- Region
- Price
- Discount
- Weather Condition
- Promotion
- Competitor Pricing
- Seasonality
- Epidemic
- Year
- Month
- Day
- Day of Week

These features are used as inputs to the trained prediction model.

## 🎯 Project Objectives

- Analyze historical product sales data.
- Identify patterns and factors influencing product demand.
- Apply Machine Learning techniques to predict product demand.
- Visualize data and analytical results.
- Integrate a trained Machine Learning model with a Flask web application.
- Develop an interactive interface for generating predictions.

## 🚀 Future Enhancements

- Integration of real-time sales data.
- Improved prediction accuracy through model optimization.
- Interactive product demand forecasting.
- Database integration for storing prediction history.
- Deployment on a cloud platform.

## 👨‍💻 Author

**Krishna Chauhan**

Information Technology Engineering Student

- **GitHub:** [Krishna Chauhan](https://github.com/krishnachauhan13)
- **LinkedIn:** [Krishna Chauhan](https://www.linkedin.com/in/krishna-07c/)

---

⭐ If you find this project interesting, consider giving the repository a star!

**Developed as a Data Science and Machine Learning project.**
