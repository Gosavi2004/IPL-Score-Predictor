🏏 IPL Score Prediction Using Machine Learning
📌 Project Overview

This project aims to predict the final score of an IPL inning using machine learning techniques.
It uses match conditions such as current score, overs, wickets, and recent performance to forecast the total score.

🎯 Objective

To design and implement a regression-based machine learning model that predicts IPL inning scores using historical match and player performance data.

🧠 Key Features
End-to-end ML pipeline (Data Ingestion → Transformation → Model Training)
Feature engineering using match statistics
Real-time prediction using Streamlit UI
Model evaluation using MAE and R² Score

IPL-Score-Prediction/
│
├── artifacts/                # Generated files
│   ├── data.csv
│   ├── train.csv
│   ├── test.csv
│   ├── preprocessor.pkl
│   └── model.pkl
│
├── notebooks/               # Jupyter notebooks
│   ├── data/
│       └── ipl_data.csv
│  
├── src/
│   ├── components/
│   │    ├── data_ingestion.py
│   │    ├── data_transformation.py
│   │    └── model_trainer.py
│   │
│   ├── pipeline/
│   │    └── training_pipeline.py
│   │
│   ├── exception.py
│   ├── logger.py
│   └── utils.py
│
├── app.py                   # Streamlit UI
├── requirements.txt
├── setup.py
└── README.md

⚙️ Technologies Used
Python
Pandas, NumPy
Scikit-learn
XGBoost / RandomForest
Streamlit

🔄 Workflow
Data Ingestion
Load dataset
Split into train and test
Data Transformation
Feature selection
Encoding categorical variables
Scaling numerical features
Model Training
Train regression model
Evaluate using MAE and R²
Prediction
User inputs match data
Model predicts final score

📊 Features Used
Current Runs
Wickets Fallen
Overs Completed
Runs in Last 5 Overs
Wickets in Last 5 Overs
Batting Team
Bowling Team
Venue

▶️ How to Run the Project
1. Clone the repository
git clone <your-repo-link>
cd IPL-Score-Prediction
2. Create virtual environment
python -m venv venv
venv\Scripts\activate
3. Install dependencies
pip install -r requirements.txt
4. Run training pipeline
python -m src.pipeline.training_pipeline
5. Run Streamlit app
streamlit run app.py

🌐 Output
User-friendly web interface
Real-time IPL score prediction

📈 Model Performance
Mean Absolute Error (MAE): ~10–20 runs
R² Score: ~0.90+

🚀 Future Enhancements
Use deep learning models (LSTM)
Add live match API integration
Predict win probability
Improve UI with visualizations