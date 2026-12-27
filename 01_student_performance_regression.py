


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score


# ==========================================
# 2. Load Dataset
# ==========================================

df=pd.read_csv(r"d:\userss\Video\rote\AI\Python\Assignment\6\1797377547504-eb4c4c9d9e0198f8.csv")
print("Dataset Shape:", df.shape)
print(df.head())
print(df.info())


# ==========================================
# 3. Data Preprocessing
# ==========================================

# Separate Features and Target

X = df.drop(columns=[
    'Unnamed: 0',
    'MathScore',
    'ReadingScore',
    'WritingScore'
])

y = df['MathScore']

print("X Shape:", X.shape)
print("y Shape:", y.shape)


# Split Data

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("X_train:", X_train.shape)
print("X_test:", X_test.shape)




cat_cols = [
    'Gender',
    'EthnicGroup',
    'ParentEduc',
    'LunchType',
    'TestPrep',
    'ParentMaritalStatus',
    'PracticeSport',
    'IsFirstChild',
    'TransportMeans',
    'WklyStudyHours'
]

num_cols = ['NrSiblings']


# Create Imputers

cat_imputer = SimpleImputer(
    strategy='constant',
    fill_value='Unknown'
)

num_imputer = SimpleImputer(
    strategy='median'
)


# Fit on Training Data and Transform Both Sets

X_train[cat_cols] = cat_imputer.fit_transform(X_train[cat_cols])
X_test[cat_cols] = cat_imputer.transform(X_test[cat_cols])

X_train[num_cols] = num_imputer.fit_transform(X_train[num_cols])
X_test[num_cols] = num_imputer.transform(X_test[num_cols])


# Check Missing Values

print("Missing Values in Train:")
print(X_train.isnull().sum())

print("Missing Values in Test:")
print(X_test.isnull().sum())




plt.figure(figsize=(6, 4))

sns.boxplot(x=X_train['NrSiblings'])

plt.title('Outliers in NrSiblings')
plt.show()


# IQR Method

Q1 = X_train['NrSiblings'].quantile(0.25)
Q3 = X_train['NrSiblings'].quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = X_train[
    (X_train['NrSiblings'] < lower) |
    (X_train['NrSiblings'] > upper)
]

print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)
print("Lower Bound:", lower)
print("Upper Bound:", upper)

print("Number of Outliers:", len(outliers))
print(outliers['NrSiblings'].value_counts().sort_index())


# Keep Outliers because they are valid family sizes.



encoder = OneHotEncoder(
    handle_unknown='ignore',
    sparse_output=False
)


# Fit and Transform Training Data

X_train_encoded = encoder.fit_transform(
    X_train[cat_cols]
)


# Transform Testing Data

X_test_encoded = encoder.transform(
    X_test[cat_cols]
)


# Convert Encoded Arrays to DataFrames

encoded_cols = encoder.get_feature_names_out(cat_cols)

X_train_encoded = pd.DataFrame(
    X_train_encoded,
    columns=encoded_cols,
    index=X_train.index
)

X_test_encoded = pd.DataFrame(
    X_test_encoded,
    columns=encoded_cols,
    index=X_test.index
)


# Combine Numerical and Encoded Features

X_train = pd.concat(
    [X_train[num_cols], X_train_encoded],
    axis=1
)

X_test = pd.concat(
    [X_test[num_cols], X_test_encoded],
    axis=1
)

print("Final X_train Shape:", X_train.shape)
print("Final X_test Shape:", X_test.shape)


# ==========================================
# 4. Exploratory Data Analysis (EDA)
# ==========================================


plt.figure(figsize=(8, 5))

sns.histplot(y_train, bins=30, kde=True)

plt.title('Distribution of MathScore')
plt.xlabel('MathScore')
plt.ylabel('Frequency')

plt.show()




corr = pd.concat(
    [X_train, y_train],
    axis=1
).corr()

plt.figure(figsize=(16, 12))

sns.heatmap(
    corr,
    annot=False,
    cmap='coolwarm'
)

plt.title('Correlation Matrix')

plt.show()



scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)

X_test_scaled = scaler.transform(X_test)


# ==========================================
# 6. Model Training
# ==========================================

model = LinearRegression()

model.fit(
    X_train_scaled,
    y_train
)


# ==========================================
# 7. Prediction
# ==========================================

y_pred = model.predict(X_test_scaled)


# ==========================================
# 8. Model Evaluation
# ==========================================

mse = mean_squared_error(y_test, y_pred)

r2 = r2_score(y_test, y_pred)

rmse = np.sqrt(mse)

print("MSE:", mse)
print("RMSE:", rmse)
print("R2 Score:", r2)


# ==========================================
# 9. Actual vs Predicted Plot
# ==========================================

plt.figure(figsize=(8, 5))

plt.scatter(
    y_test,
    y_pred,
    alpha=0.5
)

plt.plot(
    [y_test.min(), y_test.max()],
    [y_test.min(), y_test.max()],
    'r--'
)

plt.xlabel('Actual MathScore')
plt.ylabel('Predicted MathScore')

plt.title('Actual vs Predicted MathScore')

plt.show()


# ==========================================
# 10. Conclusion
# ==========================================

print("Conclusion:")
print("Linear Regression was used to predict MathScore.")
print("MSE:", mse)
print("RMSE:", rmse)
print("R2 Score:", r2)

print(
    "The model explains approximately",
    round(r2 * 100, 2),
    "% of the variation in MathScore."
)
