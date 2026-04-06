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
        model2=LogisticRegression(max_iter=1000)
        scores=cross_val_score(model2,X_scaled,y,cv=5,scoring='accuracy')
        print("All 5 Accuracy Scores:",scores)
        print("True Average Accuracy:",scores.mean())
        model2.fit(X_scaled,y)
        weights = pd.Series(model2.coef_[0], index=X.columns)

        fig = plt.Figure(figsize=(10,6))
        ax = fig.add_subplot(111)

        weights.sort_values().plot(kind='barh', ax=ax)
        ax.set_title("Feature Weights (Logistic Regression)")
        ax.set_xlabel("Weight Value")

        canvas = FigureCanvasTkAgg(fig, master=frame)
        canvas.draw()
        canvas.get_tk_widget().grid(row=0, column=0, padx=5, pady=5)

#print("Correlation with Target:\n", correlations)

