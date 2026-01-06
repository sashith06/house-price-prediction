import numpy as np
import joblib
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error
from sklearn.linear_model import LinearRegression
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.model_selection import train_test_split
import pandas as pd

data = pd.read_csv('house_data.csv')
print(data.head())
print(data.info())
print(data.isnull().sum())
print(data.describe())


# Separate features and target
X = data.drop("Price_LKR", axis=1)
y = data["Price_LKR"]

# Encode categorical column (Location)
categorical_features = ["Location"]
numerical_features = ["Bedrooms", "Bathrooms", "Area_sqft", "House_Age"]

preprocessor = ColumnTransformer(
    transformers=[
        ("cat", OneHotEncoder(drop="first"), categorical_features),
        ("num", "passthrough", numerical_features)
    ]
)

# Apply transformations
X_processed = preprocessor.fit_transform(X)

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X_processed, y, test_size=0.2, random_state=42
)

print("Training samples:", X_train.shape)
print("Testing samples:", X_test.shape)


# Train the model
model = LinearRegression()
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# Evaluation
r2 = r2_score(y_test, y_pred)
mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))

print("\nModel Evaluation:")
print("R² Score:", r2)
print("MAE:", mae)
print("RMSE:", rmse)

# Save model and preprocessor
joblib.dump(model, "house_price_model.pkl")
joblib.dump(preprocessor, "preprocessor.pkl")

print("\nModel saved successfully!")
