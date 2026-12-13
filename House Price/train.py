import pandas as pd

train = pd.read_csv("train.csv")

train.info()

print(train.describe(include="all"))

missing_values = train.isnull().sum()
print(missing_values[missing_values > 0])

less = missing_values[missing_values < 1000].index
over = missing_values[missing_values >= 1000].index

numeric_fuatures = train[less].select_dtypes(include=['number']).columns
train[numeric_fuatures] = train[numeric_fuatures].fillna(train[numeric_fuatures].median())

kategorical_features = train[less].select_dtypes(include=['object', 'string']).columns

for column in kategorical_features:
    train[column] = train[column].fillna(train[column].mode()[0])
