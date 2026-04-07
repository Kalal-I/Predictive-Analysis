from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import cross_val_score
from sklearn.preprocessing import StandardScaler
import pandas as pd
class knn:
    def preprocessing(self,df):
        df=df.drop_duplicates()
        df=df.dropna()
        return df
    def __init__(self,df):
        self.df = self.preprocessing(df)
    def model(self):
        X = self.df.drop('target', axis=1)
        y = self.df['target']

        # Scaling (required for KNN)
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)

        # Model
        model = KNeighborsClassifier(n_neighbors=7)

        # Cross-validation
        scores = cross_val_score(model, X_scaled, y, cv=10, scoring='accuracy')

        # Train final model
        model.fit(X_scaled, y)

        # Store for prediction
        self.knn_model = model
        self.knn_scaler = scaler
        self.knn_accuracy = scores.mean()
    def predict_knn(self, input_list):
        self.model()
        input_df = pd.DataFrame([input_list], columns= ['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal'])
        input_scaled = self.knn_scaler.transform(input_df)

        prob = self.knn_model.predict_proba(input_scaled)[0][0]
        risk_percent = prob * 100

        return [risk_percent,self.knn_accuracy]

