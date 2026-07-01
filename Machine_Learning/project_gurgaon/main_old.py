import pandas as pd
import numpy as np
from sklearn.model_selection import StratifiedShuffleSplit
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler,OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import root_mean_squared_error
from sklearn.model_selection import cross_val_score

# 1. Load the data
housing = pd.read_csv('housing.csv')

# 2. create a stratified test set
housing['income_cat'] = pd.cut(housing['median_income'],bins=[0,1.5,3.0,4.5,6.0,np.inf],labels=[1,2,3,4,5])

split = StratifiedShuffleSplit(n_splits=1,test_size=0.2,random_state=42)

for train_index, test_index in split.split(housing,housing['income_cat']):
    strat_train_set = housing.loc[train_index].drop('income_cat',axis=1)
    strat_test_set = housing.loc[test_index].drop('income_cat',axis=1)

# 3. work only on the training data
housing = strat_train_set.copy()

# 4.separate features and labels
housing_labels = housing['median_house_value'].copy()
housing = housing.drop('median_house_value',axis=1)

print(housing)

# 5. separate numerical and categorical columns
num_attr = housing.drop('ocean_proximity',axis=1).columns.tolist()
cat_attr = ['ocean_proximity']

# 6. making Pipeline
# for numerical attributes
num_pipeline = Pipeline([
    ('impute',SimpleImputer(strategy='median')), # for nan 
    ('scaler',StandardScaler()), # for scaling 
])
# for categorical columns
cat_pipeline = Pipeline([
    ('onehot',OneHotEncoder(handle_unknown='ignore')), # categorical -> ordinal
])

# construct the full Pipeline
full_pipeline = ColumnTransformer([
    ('num',num_pipeline,num_attr),
    ('cat',cat_pipeline,cat_attr),
])

# 7. Transformed the data (returns np array)
housing_prepared = full_pipeline.fit_transform(housing)

# 8. train the model

# LinearRegression Model
lin_reg = LinearRegression()
lin_reg.fit(housing_prepared,housing_labels)
lin_preds = lin_reg.predict(housing_prepared)
lin_rmse = root_mean_squared_error(housing_labels,lin_preds)
# print(f'The root mean squared for Linear Regression is {lin_rmse}')

# checking overfitting model using cross_val_score
lin_rmses = -cross_val_score(lin_reg,housing_prepared,housing_labels,scoring="neg_root_mean_squared_error", cv=10)
print(pd.Series(lin_rmses).describe())

# DecisionTree Model
dt_reg = DecisionTreeRegressor()
dt_reg.fit(housing_prepared,housing_labels)
dt_preds = dt_reg.predict(housing_prepared)
# dt_rmse = root_mean_squared_error(housing_labels,dt_preds)
# print(f'The root mean squared for DecisionTreeRegressor is {dt_rmse}')

# checking overfitting model using cross_val_score
dt_rmses = -cross_val_score(dt_reg,housing_prepared,housing_labels,scoring="neg_root_mean_squared_error", cv=10)
print(pd.Series(dt_rmses).describe())

# RandomForest Model
rf_reg = RandomForestRegressor()
rf_reg.fit(housing_prepared,housing_labels)
rf_preds = rf_reg.predict(housing_prepared)
rf_rmse = root_mean_squared_error(housing_labels,rf_preds)
# print(f'The root mean squared for RandomForestRegressor is {rf_rmse}')
# checking overfitting model using cross_val_score
rf_rmses = -cross_val_score(rf_reg,housing_prepared,housing_labels,scoring="neg_root_mean_squared_error", cv=10)
print(pd.Series(rf_rmses).describe())