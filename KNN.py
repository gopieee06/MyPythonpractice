import numpy as np 
import pandas as pd 
from sklearn.model_selection import train_test_split 
from sklearn.neighbors import KNeighborsClassifier 
from sklearn.metrics import accuracy_score, classification_report 
from sklearn.datasets import load_iris 
# Load dataset 
data = load_iris() 
X = data.data 
y = data.target  # Split data into training and testing sets 
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42) 
knn = KNeighborsClassifier(n_neighbors=5) 
# Train the classifier 
knn.fit(X_train, y_train) 
# Make predictions 
y_pred = knn.predict(X_test)
# Evaluate the classifier 
print(f'Accuracy: {accuracy_score(y_test, y_pred)}') 
print(classification_report(y_test, y_pred)) 
from sklearn.model_selection import GridSearchCV 
# Define the parameter grid 
param_grid = { 
 'n_neighbors': [3, 5, 7, 9, 11] 
} 
# Create a GridSearchCV object 
grid_search = GridSearchCV(estimator=KNeighborsClassifier(), 
param_grid=param_grid, 
cv=5, 
scoring='accuracy') 
# Fit GridSearchCV 
grid_search.fit(X_train, y_train) 
# Print the best parameters and best score 
print(f'Best parameters: {grid_search.best_params_}')
print(f'Best score: {grid_search.best_score_}') 
# Make predictions with the best model 
best_knn = grid_search.best_estimator_ 
y_pred = best_knn.predict(X_test) 
# Evaluate the best model 
print(f'Accuracy with best parameters: {accuracy_score(y_test, y_pred)}') 
print(classification_report(y_test, y_pred)) 