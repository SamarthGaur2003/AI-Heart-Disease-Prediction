# AI-Powered Heart Disease Prediction and Risk Assessment System

**CardioVision** is an AI-powered web application developed as part of the **Lenovo Leap Internship Program**. The application uses Machine Learning algorithms to predict the likelihood of heart disease based on patient medical information. It also classifies patients into **Low**, **Moderate**, or **High** risk groups and provides health interpretation to support early healthcare awareness.

## Features

- Heart disease prediction using Machine Learning
- Patient risk group classification
- Real-time prediction through Streamlit
- Interactive and user-friendly interface
- Health interpretation based on prediction results

## Technologies Used

- Python
- Streamlit
- Scikit-learn
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Joblib

## Machine Learning Models

- Logistic Regression
- Decision Tree
- Random Forest
- Gaussian Naive Bayes
- K-Means Clustering (Patient Risk Segmentation)

## Project Structure

```
Heart-Disease-Prediction/
│
├── app.py
├── best_pipeline.pkl
├── cluster_pipeline.pkl
├── cluster_risk_map.pkl
├── requirements.txt
├── README.md
└── dataset/
```

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/your-repository-name.git
```

Navigate to the project directory:

```bash
cd your-repository-name
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

If Streamlit is not recognized:

```bash
python -m streamlit run app.py
```

The application will open automatically in your browser.

## Sustainable Development Goal (SDG)

**SDG 3 – Good Health and Well-being**

This project contributes to SDG 3 by using Artificial Intelligence to support early heart disease risk assessment and promote preventive healthcare awareness.

## Disclaimer

This application is developed for educational purposes as part of the Lenovo Leap Internship Program. The predictions are generated using machine learning models and should not be considered a substitute for professional medical diagnosis or treatment.
