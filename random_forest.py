from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import cross_val_score
from sklearn.preprocessing import StandardScaler
import pandas as pd

def preprocessing(df):
    df = df.drop_duplicates()
    df = df.dropna()
    return df

df = pd.read_csv("heart.csv")
df = preprocessing(df)

X = df.drop('target', axis=1)
y = df['target']

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
X_scaled = pd.DataFrame(X_scaled, columns=X.columns)

rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
rf_scores = cross_val_score(rf_model, X_scaled, y, cv=13, scoring='accuracy')

print("Random Forest 10-Fold Scores:", rf_scores)
print("Random Forest True Average Accuracy:", rf_scores.mean())