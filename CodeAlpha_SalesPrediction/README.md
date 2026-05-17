📈 Sales Prediction Pro

An interactive Machine Learning web application built with Streamlit that predicts sales based on advertising budgets (TV, Radio, Newspaper). The app provides real-time predictions, ROI analysis, and interactive data visualization with a modern UI.

🚀 Demo

🎯 Adjust advertising budgets and instantly predict sales performance

📺 TV Budget
📻 Radio Budget
📰 Newspaper Budget
📊 Real-time Sales Prediction
📈 ROI Analysis
📜 Prediction History
🧠 Project Overview

This project uses a trained Machine Learning regression model to estimate sales based on marketing spend.

It is designed for:

Marketing budget optimization
Business decision support
Data science portfolio demonstration
ML model deployment with Streamlit
🏗️ Project Structure
CodeAlpha_SalesPrediction/
│
├── data/
│   └── Advertising.csv
│
├── src/
│   └── train.py
│
├── models/
│   ├── model.pkl
│   └── scaler.pkl
│
├── app.py
├── requirements.txt 
└── README.md
⚙️ Features
🎛️ Interactive Controls
Adjustable sliders for:
TV advertising budget
Radio advertising budget
Newspaper advertising budget
📊 Real-Time Prediction
Instant sales prediction using ML model
ROI (Return on Investment) calculation
Automatic sales categorization:
🔻 Low Sales
⚖️ Medium Sales
🚀 High Sales
📈 Data Visualization
Budget distribution chart (Plotly Bar Chart)
Dynamic updates based on user input
📜 History Tracking
Stores last 10 predictions
Displays timestamp, inputs, and results
🎨 Modern UI/UX
Glassmorphism design
Dark theme interface
Smooth animations
Responsive layout
🧠 Machine Learning Model

The model is trained using regression techniques on advertising data.

Input Features:
Feature	Description
TV	TV advertising budget
Radio	Radio advertising budget
Newspaper	Newspaper advertising budget
Output:
Predicted Sales (continuous value)
📦 Installation
1️⃣ Clone the repository
git clone https://github.com/Oumaima-boujlaib/CodeAlpha_SalesPrediction.git
cd CodeAlpha_SalesPrediction
2️⃣ Create virtual environment (optional)
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
3️⃣ Install dependencies
pip install -r requirements.txt
▶️ Run the Application
streamlit run app.py

Then open in browser:

http://localhost:8501
📦 Requirements
streamlit
pandas
numpy
scikit-learn
plotly
📊 How It Works
User adjusts advertising budgets using sliders
Data is sent to trained ML model (model.pkl)
Model predicts expected sales

App calculates ROI:

ROI=
Total Budget
Predicted Sales
	​

×100
Results are displayed with:
Metrics cards
Category badge
Visualization chart
History tracking
📈 Example Output
TV	Radio	Newspaper	Predicted Sales	ROI
150	25	30	25.4	12.5x
🎯 Business Value

This project helps to:

Optimize advertising budget allocation
Understand marketing impact on sales
Support data-driven decision making
Simulate real-world business forecasting
🚀 Future Improvements
📡 Deploy on Streamlit Cloud / AWS
🧾 Export predictions to PDF/CSV
🔐 Add user authentication system
📊 Add multiple ML models comparison
🧠 Improve model with feature engineering
🗄️ Add database (PostgreSQL / MongoDB)
👨‍💻 Author

Oumaima Boujlaib

💼 Data Science & AI Student
📊 Machine Learning & Analytics Enthusiast
🚀 Passionate about AI deployment
⭐ Project Goal

This project demonstrates:

End-to-end Machine Learning workflow
Model deployment using Streamlit
Interactive UI/UX design
Business-oriented data science application

⭐ If you like this project

Give it a ⭐ on GitHub and feel free to fork it!