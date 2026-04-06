import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score,classification_report,confusion_matrix
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import cross_val_score
def preprocessing(df):
    df=df.drop_duplicates()
    df=df.dropna()
    return df
df=pd.read_csv("heart.csv")
df=preprocessing(df)
'''correlations = df.corr()['target'].sort_values(ascending=False)
#print("Correlation with Target:\n", correlations)

plt.figure(figsize=(12, 8))
sns.heatmap(df.corr(), annot=True, cmap='coolwarm',)
plt.title("Feature Correlation Heatmap")
#plt.show()'''

y=df['target']
X=df.drop('target',axis=1)
'''
X_train,X_test,y_train,y_test=train_test_split(X,y,train_size=0.8,random_state=1)
scaler=StandardScaler()
X_train=scaler.fit_transform(X_train)
X_test=scaler.fit_transform(X_test)
X_train=pd.DataFrame(X_train, columns=X.columns)
X_test=pd.DataFrame(X_test, columns=X.columns)
model=LogisticRegression(max_iter=1000,random_state=1)
model.fit(X_train,y_train)
y_pred=model.predict(X_test)
#print(classification_report(y_test,y_pred))
#print(accuracy_score(y_test,y_pred))
#print(confusion_matrix(y_test,y_pred))

X_train=X_train.drop('fbs',axis=1)
X_train=X_train.drop('chol',axis=1)
X_test=X_test.drop('fbs',axis=1)
X_test=X_test.drop('chol',axis=1)
model.fit(X_train,y_train)
y_pred=model.predict(X_test)
#print(classification_report(y_test,y_pred))
#print(accuracy_score(y_test,y_pred))
#print(confusion_matrix(y_test,y_pred))'''
scaler=StandardScaler()
X_scaled=scaler.fit_transform(X)
X_scaled=pd.DataFrame(X_scaled,columns=X.columns)
model2=LogisticRegression(max_iter=1000)
scores=cross_val_score(model2,X_scaled,y,cv=5,scoring='accuracy')
print("All 5 Accuracy Scores:",scores)
print("True Average Accuracy:",scores.mean())
model2.fit(X_scaled,y)

