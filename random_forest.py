from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import cross_val_score
from sklearn.preprocessing import StandardScaler
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class RandomForest:
    def preprocessing(self,df):
        df = df.drop_duplicates()
        df = df.dropna()
        return df

    def __init__(self,df):
        self.df = self.preprocessing(df) 
    def show_graph(self,frame): 

        X = self.df.drop('target', axis=1)
        y = self.df['target']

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
        self.model = rf_model
        self.scaler = scaler
        self.accuracy = rf_scores.mean()
        fig, ax = plt.subplots(figsize=(10,6))

        ax.bar(importances.index, importances.values)
        ax.set_title("Feature Importance - Random Forest")
        ax.set_xlabel("Features")
        ax.set_ylabel("Importance Score")
        ax.tick_params(axis='x', rotation=45)

        fig.tight_layout()

        canvas = FigureCanvasTkAgg(fig, master=frame)
        canvas.draw()
        canvas.get_tk_widget().grid(row=0, column=0, padx=5, pady=5)

        plt.close(fig)
    def predict(self, input_list):
        X = self.df.drop('target', axis=1)
        y = self.df['target']

        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)
        X_scaled = pd.DataFrame(X_scaled, columns=X.columns)

        rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
        rf_scores = cross_val_score(rf_model, X_scaled, y, cv=13, scoring='accuracy')

        print("Random Forest 10-Fold Scores:", rf_scores)
        print("Random Forest True Average Accuracy:", rf_scores.mean())

        rf_model.fit(X_scaled, y)
        self.model = rf_model
        self.scaler = scaler
        self.accuracy = rf_scores.mean()
        input_df = pd.DataFrame([input_list], columns= ['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal'])
        input_scaled = self.scaler.transform(input_df)
        prob = self.model.predict_proba(input_scaled)[0][0]

        risk_percent = prob * 100

        return [risk_percent,self.accuracy]