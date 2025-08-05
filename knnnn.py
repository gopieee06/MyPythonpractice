import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier 
from sklearn.metrics import accuracy_score,classification_report
from sklearn.datasets import load_iris
data = load_iris()
x = data.data
y = data.target
x_train,x_test,y_train,y_test = train_test_split(x,y,test_size=0.3,random_state=42)
knn = KNeighborsClassifier(n_neighbors=7)
knn.fit(x_train,y_train)
y_pred = knn.predict(x_test)
print(f"Accuracy : {accuracy_score(y_test,y_pred)} ")
print(classification_report(y_test,y_pred))
from sklearn.model_selection import GridSearchCV
param_grid = {
    'n_neighbors' : [1,2,3,4,5,6,7]
}
grid_search = GridSearchCV(estimator=KNeighborsClassifier(),param_grid=param_grid,cv=5,scoring='accuracy')
grid_search.fit(x_train,y_train)
print(f"Best parameters : {grid_search.best_params_}")
print(f"Best Score : {grid_search.best_score_}")
best_knn = grid_search.best_estimator_
y_pred = best_knn.predict(x_test)
print(f"Accuracy with best parameters : {accuracy_score(y_test,y_pred)}")
print(classification_report(y_test,y_pred))