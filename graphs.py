import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
df = pd.read_csv(r"Predictive-Analysis\heart.csv")
df = df.drop_duplicates().dropna()
#print(df.columns)

class graph:
    def __init__(self,df):
        self.df = df
    def heat_map(self):
        plt.figure()
        sns.heatmap(self.df.corr(),annot = True,cmap="coolwarm")
        plt.show()
    def scatter_plot(self):
        plt.figure()
        sns.countplot(x='cp', hue='target', data=df)
        plt.show()
        plt.bar(df["age"],len(df["target"]))
        plt.show()
temp = graph(df)
temp.heat_map() 
temp.scatter_plot()    