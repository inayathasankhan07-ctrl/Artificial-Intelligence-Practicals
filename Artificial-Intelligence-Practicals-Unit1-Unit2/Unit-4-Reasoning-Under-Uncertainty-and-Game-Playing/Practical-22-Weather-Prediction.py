from sklearn.naive_bayes import GaussianNB

# Training data [Temperature, Humidity]
X = [
    [30, 40],
    [32, 45],
    [25, 80],
    [22, 90],
    [28, 60],
    [20, 85],
    [35, 30],
    [27, 75]
]

# Weather conditions
y = [
    "Sunny",
    "Sunny",
    "Rainy",
    "Rainy",
    "Cloudy",
    "Rainy",
    "Sunny",
    "Cloudy"
]

# Train model
model = GaussianNB()
model.fit(X, y)

# User input
temperature = float(input("Enter temperature: "))
humidity = float(input("Enter humidity: "))

# Prediction
prediction = model.predict([[temperature, humidity]])

print("Predicted Weather:", prediction[0])

