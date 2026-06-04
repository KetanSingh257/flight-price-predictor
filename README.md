# ✈️ Flight Price Prediction using Machine Learning

A web-based Flight Price Prediction application built using **Python, Scikit-Learn, Random Forest Regressor, and Streamlit**. The application predicts airline ticket prices based on flight details such as airline, source city, destination city, departure time, arrival time, travel class, number of stops, duration, and days left before departure.

---

## 🚀 Live Features

- Predict flight ticket prices instantly
- Interactive and user-friendly web interface
- Real-time predictions using a trained Machine Learning model
- Supports multiple airlines and cities
- Built with Streamlit for easy deployment
- Clean and responsive UI

---

## 📊 Model Performance

| Metric | Value |
|----------|----------|
| R² Score | 0.9848 |
| MAE (Mean Absolute Error) | 1085 |
| RMSE (Root Mean Squared Error) | 2798 |

The Random Forest Regressor achieved excellent performance, explaining approximately **98.48% of the variance** in flight prices.

---

## 🛠️ Tech Stack

- Python
- Pandas
- NumPy
- Scikit-Learn
- Random Forest Regressor
- Joblib
- Streamlit

---

## 📂 Project Structure

```text
FlightPricePrediction/
│
├── app.py
├── flight_price_model.pkl
├── Indian Airlines.csv
├── requirements.txt
└── README.md
```

---

## 📈 Features Used for Prediction

The model uses the following inputs:

- Airline
- Source City
- Destination City
- Departure Time
- Arrival Time
- Number of Stops
- Travel Class
- Flight Duration
- Days Left Before Departure

---

## 🧠 Machine Learning Workflow

### 1. Data Collection
Flight dataset containing information about:
- Airlines
- Cities
- Timings
- Stops
- Ticket Prices

### 2. Data Preprocessing
- Handling categorical features
- One-Hot Encoding
- Feature Selection
- Train-Test Split

### 3. Model Training
A Random Forest Regressor was trained using:

```python
RandomForestRegressor(
    n_estimators=100,
    random_state=42,
    n_jobs=-1
)
```

### 4. Model Evaluation
Performance was evaluated using:
- MAE
- RMSE
- R² Score

### 5. Deployment
The trained model was integrated into a Streamlit web application.

---

## 💻 Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/FlightPricePrediction.git
cd FlightPricePrediction
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

---

## 📸 Application Preview

### Home Page
- User selects flight details
- Provides flight information through dropdown menus

### Prediction Page
- Displays estimated ticket price
- Shows flight summary

(Add screenshots here)

---

## 🎯 Future Improvements

- XGBoost implementation
- Flight route visualization
- Interactive charts and analytics
- Historical price trends
- Mobile-responsive design
- Cloud deployment

---

## 👨‍💻 Author

**Ketan Pratap Singh**

First-Year Computer Science Engineering Student

---

## ⭐ Project Highlights

✔ End-to-End Machine Learning Project

✔ Data Preprocessing and Feature Engineering

✔ Random Forest Regression Model

✔ Interactive Streamlit Web Application

✔ Real-Time Flight Price Prediction

✔ Portfolio and Resume Ready

---

If you found this project useful, consider giving it a ⭐ on GitHub.