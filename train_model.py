import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestClassifier

# Load dataset
df = pd.read_csv("student_stress_dataset_raw.csv")

# Define columns
num_cols = ['Age','Daily_Walk_km','Screen_Time_hrs','Sleep_hrs','Study_Work_hrs']
cat_cols = ['Gender','Activity_Level','Diet_Quality','Caffeine_Intake']
target = 'Stress_Level'

# Fill missing values
for col in num_cols:
    df[col] = df[col].fillna(df[col].mean())

for col in cat_cols:
    df[col] = df[col].fillna(df[col].mode()[0])

# Clean text
for col in cat_cols + [target]:
    df[col] = df[col].str.lower().str.strip()

# Encode categorical features
encoders = {}
for col in cat_cols:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    encoders[col] = le

# Encode target
target_encoder = LabelEncoder()
df[target] = target_encoder.fit_transform(df[target])

# Split
X = df.drop(target, axis=1)
y = df[target]

# Scale numeric features
scaler = StandardScaler()
X[num_cols] = scaler.fit_transform(X[num_cols])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Train model
model = RandomForestClassifier(n_estimators=200, random_state=42)
model.fit(X_train, y_train)

# Save everything
joblib.dump(model, "model.pkl")
joblib.dump(scaler, "scaler.pkl")
joblib.dump(encoders, "encoders.pkl")
joblib.dump(target_encoder, "target_encoder.pkl")

print("✅ Model trained & saved successfully!")