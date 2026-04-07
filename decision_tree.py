from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score, classification_report
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class DecisionTree:
    def __init__(self,df):
        self.df = df

    def show_graph(self,frame):
        self.frame = frame
        for widget in self.frame.winfo_children():
            widget.destroy()

        x = self.df.drop("target",axis = 1)
        y = self.df["target"]

        X_train,X_test,y_train,y_test = train_test_split(x,y,test_size=0.2,random_state=42)

        self.model = DecisionTreeClassifier(max_depth=3,random_state=42)
        self.model.fit(X_train, y_train)
        y_pred = self.model.predict(X_test)
        
        print("Accuracy:", accuracy_score(y_test, y_pred))

        fig1 = plt.Figure(figsize=(10,6))
        ax1 = fig1.add_subplot(111)
        importance = pd.Series(self.model.feature_importances_, index=x.columns)
        importance.sort_values().plot(kind='barh', ax=ax1)
        ax1.set_title("Feature Importance")

        canvas = FigureCanvasTkAgg(fig1, master=self.frame)
        canvas.draw()
        canvas.get_tk_widget().grid(row=0, column=0, padx=5, pady=5)

        plt.figure(figsize=(25,15))
        plot_tree(
            self.model,
            feature_names=x.columns,
            class_names=['Disease', 'No Disease'],
            filled=True,
            fontsize=14
        )
        plt.show()

    def predict(self,lst):
        x = self.df.drop("target",axis = 1)
        y = self.df["target"]
        X_train,X_test,y_train,y_test = train_test_split(x,y,test_size=0.2,random_state=42)

        self.model = DecisionTreeClassifier(max_depth=3,random_state=42)
        self.model.fit(X_train, y_train)
        y_pred = self.model.predict(X_test)
        acc = accuracy_score(y_test, y_pred)
        df_new = pd.DataFrame([lst],columns = ['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 'thalach',
       'exang', 'oldpeak', 'slope', 'ca', 'thal'])
        print(x.columns)
        pred = self.model.predict_proba(df_new)
        print(pred)
        return [pred[0][0]*100,acc]
