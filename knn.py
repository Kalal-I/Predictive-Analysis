from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import cross_val_score
from sklearn.preprocessing import StandardScaler
import pandas as pd
def preprocessing(df):
    df=df.drop_duplicates()
    df=df.dropna()
    return df
df=pd.read_csv("heart.csv")
df=preprocessing(df)
X=df.drop('target',axis=1)
y=df['target']
scaler=StandardScaler()
X_scaled=scaler.fit_transform(X)
X_scaled=pd.DataFrame(X_scaled,columns=X.columns)

knn_model=KNeighborsClassifier(n_neighbors=7)
knn_scores=cross_val_score(knn_model, X_scaled, y, cv=10, scoring='accuracy')

print("KNN 5-Fold Scores:", knn_scores)
print("KNN True Average Accuracy:", knn_scores.mean())