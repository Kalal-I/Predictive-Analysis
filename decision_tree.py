from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score, classification_report
import matplotlib.pyplot as plt
import pandas as pd

class DecisionTree:
    def __init__(self,df):
        self.df = df
    def show_graph(self):
        x = self.df.drop("target",axis = 1)
        y = self.df["target"]
        #features = ["cp","ca","exang","slope","oldpeak"]
        #x = df[features]
        X_train,X_test,y_train,y_test = train_test_split(x,y,test_size=0.2,random_state=42)

        self.model = DecisionTreeClassifier(max_depth=3,random_state=42)
        self.model.fit(X_train, y_train)
        y_pred = self.model.predict(X_test)

        print("Accuracy:", accuracy_score(y_test, y_pred))
        importance = pd.Series(self.model.feature_importances_, index=x.columns)
        importance.sort_values().plot(kind='barh')
        plt.title("Feature Importance")
        plt.show()
        plt.figure(figsize=(12,8))
        plot_tree(
            self.model,
            feature_names=x.columns,
            class_names=['No Disease', 'Disease'],
            filled=True
        )
        plt.show()
    def predict(self,lst):
        #cp,ca,exang,slope,oldpeak
        df_new = pd.DataFrame([lst],columns = ["cp","ca","exang","slope","oldpeak"])
        pred = self.model.predict_proba(df_new)
        print(pred)
df = pd.read_csv(r"Predictive-Analysis\heart.csv")
df = df.drop_duplicates().dropna()
n = DecisionTree(df)
n.show_graph()
n.predict([0,0,1,1.5,5])
