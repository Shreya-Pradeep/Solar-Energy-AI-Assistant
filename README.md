# Solar Energy AI Assistant

## Project Status

The repository will be updated regularly as new features and improvements are implemented during the internship.

---

## Project Overview

The Solar Energy AI Assistant is an AI-powered application developed to analyze solar energy system data and make it easier to understand.

The project combines Machine Learning and Google Gemini to:

- Forecast solar power generation
- Generate business insights
- Monitor battery and load performance
- Answer user queries in natural language

The current implementation is built using the available internship dataset and will be extended with larger datasets in the next phase of development.

---

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Random Forest Regressor
- TensorFlow Lite
- Google Gemini API
- Git & GitHub
- Jupyter Notebook
- Visual Studio Code

---

## Project Architecture

![Project Architecture](images/Architecture diagram.png)

---

## Project Structure

```
Solar_AI_Assistant/
│
├── data/
├── images/
├── models/
├── src/
│   ├── assistant.py
│   ├── business.py
│   ├── forecast.py
│   ├── gemini_helper.py
│   ├── intent.py
│   └── preprocess.py
│
├── main.py
├── requirements.txt
└── README.md
```

---

## Modules Completed

### Data Preprocessing

- Loaded and explored the solar dataset
- Handled missing values
- Prepared data for model training

### Solar Forecasting

- Developed a Random Forest Regression model
- Evaluated forecasting performance
- Saved the trained model for prediction
- Converted the model to TensorFlow Lite

### Business Insights

Implemented automatic generation of:

- Average PV Current
- Maximum PV Current
- Battery Voltage
- Battery Health
- Load Status
- Overall System Summary

### AI Assistant

Developed an AI assistant capable of:

- Detecting user intent
- Retrieving relevant business information
- Generating responses using Google Gemini

---

## Current Features

- Solar generation forecasting
- Business insights generation
- Battery monitoring
- Load analysis
- Intent detection
- Gemini-powered natural language responses

---

## Demo

### AI Assistant

![AI Assistant Demo](images/Solar%20AI%20Assistant.png)

---

## Future Work

The following improvements are planned during the internship:

- Train the model using larger historical datasets
- Integrate weather and seasonal information
- Improve forecasting accuracy
- Develop a real-time monitoring dashboard
- Enhance AI assistant capabilities
- Add more business insights and analytics

---

## Author

**Shreya P**

B.Tech Artificial Intelligence and Machine Learning

Machine Learning Intern

