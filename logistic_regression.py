import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression

from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import cross_val_score
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
class log_reg:
    def preprocessing(self,df):
        df=df.drop_duplicates()
        df=df.dropna()
        return df
    def __init__(self,df):
        self.df = self.preprocessing(df)
    def show_graph(self,frame):
        y=self.df['target']
        X=self.df.drop('target',axis=1)
        scaler=StandardScaler()
        X_scaled=scaler.fit_transform(X)
        X_scaled=pd.DataFrame(X_scaled,columns=X.columns)
        self.model2=LogisticRegression(max_iter=1000)
        scores=cross_val_score(self.model2,X_scaled,y,cv=5,scoring='accuracy')
        print("All 5 Accuracy Scores:",scores)
        print("True Average Accuracy:",scores.mean())
        self.acc = scores.mean()
        self.lr_scaler = scaler
        self.model2.fit(X_scaled,y)
        weights = pd.Series(self.model2.coef_[0], index=X.columns)

        fig = plt.Figure(figsize=(10,6))
        ax = fig.add_subplot(111)

        weights.sort_values().plot(kind='barh', ax=ax)
        ax.set_title("Feature Weights (Logistic Regression)")
        ax.set_xlabel("Weight Value")

        canvas = FigureCanvasTkAgg(fig, master=frame)
        canvas.draw()
        canvas.get_tk_widget().grid(row=0, column=0, padx=5, pady=5)
    def get_lr_result(self, lst):
        y=self.df['target']
        X=self.df.drop('target',axis=1)
        scaler=StandardScaler()
        X_scaled=scaler.fit_transform(X)
        X_scaled=pd.DataFrame(X_scaled,columns=X.columns)
        self.model2=LogisticRegression(max_iter=1000)
        scores=cross_val_score(self.model2,X_scaled,y,cv=5,scoring='accuracy')
        print("All 5 Accuracy Scores:",scores)
        print("True Average Accuracy:",scores.mean())
        self.acc = scores.mean()
        self.lr_scaler = scaler
        self.model2.fit(X_scaled,y)
        input_df = pd.DataFrame([lst], columns= ['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal'])
        input_scaled = self.lr_scaler.transform(input_df)
        prob = self.model2.predict_proba(input_scaled)[0][0]
        risk_percent = prob * 100

        return [risk_percent,self.acc]

#print("Correlation with Target:\n", correlations)

