import joblib

# Load the trained model
model = joblib.load("models/random_forest.pkl")

def predict(input_data):

    prediction = model.predict(input_data)

    return prediction