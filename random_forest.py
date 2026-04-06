from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import cross_val_score
from sklearn.preprocessing import StandardScaler
import pandas as pd
import matplotlib.pyplot as plt

def preprocessing(df):
    df = df.drop_duplicates()
    df = df.dropna()
    return df

df = pd.read_csv(r"Predictive-Analysis\heart.csv")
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

rf_model.fit(X_scaled, y)
importances = pd.Series(rf_model.feature_importances_, index=X.columns)
importances = importances.sort_values(ascending=False)
 
plt.figure(figsize=(10, 6))
plt.bar(importances.index, importances.values, color='steelblue')
plt.title("Feature Importance - Random Forest")
plt.xlabel("Features")
plt.ylabel("Importance Score")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("feature_importance.png")
plt.show()