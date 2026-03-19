import os
import pandas as pd
import numpy as np
import pickle
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder

# 1. Path Setup (Correctly points to Backend/Data)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, 'Data', 'StudentPerformanceFactors.csv')
MODEL_DIR = os.path.join(BASE_DIR, 'models')

if not os.path.exists(MODEL_DIR):
    os.makedirs(MODEL_DIR)

print(f"--- SahyogAI Training Started ---")
print(f"Searching for data at: {DATA_PATH}")

# 2. Load Data
try:
    df = pd.read_csv(DATA_PATH)
    print(f"✔ Successfully loaded {len(df)} rows from CSV.")
except Exception as e:
    print(f"❌ ERROR: Could not read file. {e}")
    exit()

# 3. Pre-processing (Handling Categorical Data)
le = LabelEncoder()
# We target specific columns from the StudentPerformanceFactors dataset
# Adjust these column names if your CSV uses different headers
categorical_cols = ['Parental_Involvement', 'Access_to_Resources', 'Motivation_Level']
for col in categorical_cols:
    if col in df.columns:
        df[col] = le.fit_transform(df[col].astype(str))

# 4. Train the Model
# Using 'Exam_Score' as the target (Y) and others as features (X)
X = df[['Hours_Studied', 'Attendance', 'Previous_Scores']] 
y = df['Exam_Score']

model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X, y)
print("✔ AI Model trained successfully.")

# 5. Save the 'Brain' files
with open(os.path.join(MODEL_DIR, 'sahyog_model.pkl'), 'wb') as f:
    pickle.dump(model, f)
with open(os.path.join(MODEL_DIR, 'encoder.pkl'), 'wb') as f:
    pickle.dump(le, f)

print(f"✔ Files saved in: {MODEL_DIR}")
print("--- Pre-processing Complete ---")