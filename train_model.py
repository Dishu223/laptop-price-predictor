import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.metrics import r2_score, mean_absolute_error
import joblib

# 1. Load Data
print("Loading data...")
df = pd.read_csv('data/laptops.csv')

# 2. Separate Features (X) and Target (y)
X = df.drop('Price_INR', axis=1) # Input data (Specs)
y = df['Price_INR']              # Output data (Price)

# 3. Identify Categorical Columns (Text data that needs translation)
categorical_cols = ['Brand', 'Processor', 'GPU']

# 4. Create the "Translator" (Preprocessor)
# This converts text columns into numbers using OneHotEncoder
# 'passthrough' means: "Leave the number columns (RAM, Storage) alone, don't change them"
preprocessor = ColumnTransformer(
    transformers=[
        ('cat', OneHotEncoder(handle_unknown='ignore'), categorical_cols)
    ],
    remainder='passthrough' 
)

# 5. Build the Pipeline (The Brain)
# Step 1: Preprocess data
# Step 2: Use Random Forest (A powerful AI algorithm)
model = Pipeline(steps=[
    ('preprocessor', preprocessor),
    ('regressor', RandomForestRegressor(n_estimators=100, random_state=42))
])

# 6. Split Data (80% for training, 20% for testing)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 7. Train the Model
print("Training the model... (This might take a second)")
model.fit(X_train, y_train)

# 8. Test the Model
y_pred = model.predict(X_test)
score = r2_score(y_test, y_pred)
mae = mean_absolute_error(y_test, y_pred)

print(f"Model Training Complete!")
print(f"Accuracy (R2 Score): {score:.2f}") # Closer to 1.0 is better
print(f"Average Error: ₹{mae:.2f}")

# 9. Save the Brain
joblib.dump(model, 'model.joblib')
print("Model saved as 'model.joblib'")