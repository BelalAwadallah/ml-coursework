
# # ==========================================
# # Stroke Prediction - Complete Assignment
# # ==========================================

# # 1. Import Libraries
# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt
# import seaborn as sns

# from sklearn.model_selection import train_test_split
# from sklearn.preprocessing import StandardScaler
# from imblearn.over_sampling import SMOTE

# sns.set_style('whitegrid')


# # 2. Load Dataset
# df = pd.read_csv(r"d:\userss\Video\rote\AI\Python\Assignment\5\healthcare-dataset-stroke-data.csv")


# # 3. Initial Inspection
# print("First 5 Rows:")
# print(df.head())

# print("\nDataset Information:")
# df.info()

# print("\nStatistical Summary:")
# print(df.describe())


# # 4. Stroke Distribution
# plt.figure(figsize=(7, 5))
# sns.countplot(data=df, x='stroke')
# plt.title('Stroke Class Distribution')
# plt.show()


# # 5. Categorical Features Analysis
# fig, axes = plt.subplots(1, 3, figsize=(18, 5))

# sns.countplot(data=df, x='gender', hue='stroke', ax=axes[0])
# axes[0].set_title('Gender vs Stroke')

# sns.countplot(data=df, x='work_type', hue='stroke', ax=axes[1])
# axes[1].set_title('Work Type vs Stroke')
# axes[1].tick_params(axis='x', rotation=30)

# sns.countplot(data=df, x='smoking_status', hue='stroke', ax=axes[2])
# axes[2].set_title('Smoking Status vs Stroke')
# axes[2].tick_params(axis='x', rotation=30)

# plt.tight_layout()
# plt.show()


# # 6. Drop Other Gender
# df = df[df['gender'] != 'Other'].copy()


# # 7. Numerical Features Distribution
# numerical_features = ['age', 'avg_glucose_level', 'bmi']

# fig, axes = plt.subplots(1, 3, figsize=(18, 5))

# for i, col in enumerate(numerical_features):
#     sns.histplot(data=df, x=col, kde=True, ax=axes[i])
#     axes[i].set_title(f'{col} Distribution')

# plt.tight_layout()
# plt.show()


# # 8. Correlation Heatmap
# selected_features = [
#     'age', 'avg_glucose_level', 'bmi',
#     'hypertension', 'heart_disease', 'stroke'
# ]

# plt.figure(figsize=(10, 7))
# sns.heatmap(
#     df[selected_features].corr(),
#     annot=True,
#     cmap='coolwarm',
#     fmt='.2f'
# )
# plt.title('Correlation Heatmap')
# plt.show()


# # 9. Check Missing Values
# print("\nMissing Values:")
# print(df.isnull().sum())


# # 10. Fill BMI Missing Values
# bmi_median = df['bmi'].median()
# df['bmi'] = df['bmi'].fillna(bmi_median)


# # 11. Verify Missing Values
# print("\nMissing Values After Filling:")
# print(df.isnull().sum())


# # 12. Check and Remove Duplicates
# print("\nDuplicates Before:", df.duplicated().sum())

# df.drop_duplicates(inplace=True)

# print("Duplicates After:", df.duplicated().sum())


# # 13. Drop ID Column
# df.drop(columns=['id'], inplace=True)


# # 14. Detect Outliers Using Boxplot
# plt.figure(figsize=(8, 5))
# sns.boxplot(data=df, x='avg_glucose_level')
# plt.title('Average Glucose Level Outliers')
# plt.show()


# # 15. Detect Outliers Using IQR
# Q1 = df['avg_glucose_level'].quantile(0.25)
# Q3 = df['avg_glucose_level'].quantile(0.75)

# IQR = Q3 - Q1

# lower = Q1 - 1.5 * IQR
# upper = Q3 + 1.5 * IQR

# outliers = df[
#     (df['avg_glucose_level'] < lower) |
#     (df['avg_glucose_level'] > upper)
# ]

# print("\nNumber of Outliers:", len(outliers))

# # Keep outliers because they may represent real medical cases.


# # 16. Encoding Categorical Variables
# categorical_features = [
#     'gender',
#     'work_type',
#     'smoking_status',
#     'ever_married',
#     'Residence_type'
# ]

# df = pd.get_dummies(
#     df,
#     columns=categorical_features,
#     drop_first=True,
#     dtype=int
# )


# # 17. Reset Index
# df.reset_index(drop=True, inplace=True)


# # 18. Separate Features and Target
# X = df.drop(columns=['stroke'])
# y = df['stroke']


# # 19. Train Test Split
# X_train, X_test, y_train, y_test = train_test_split(
#     X,
#     y,
#     test_size=0.2,
#     random_state=42,
#     stratify=y
# )


# # 20. Verify Shapes
# print("\nDataset Shapes:")
# print("X_train:", X_train.shape)
# print("X_test:", X_test.shape)
# print("y_train:", y_train.shape)
# print("y_test:", y_test.shape)


# # 21. Feature Scaling
# scaling_features = [
#     'age',
#     'avg_glucose_level',
#     'bmi'
# ]

# scaler = StandardScaler()

# X_train = X_train.copy()
# X_test = X_test.copy()

# X_train[scaling_features] = scaler.fit_transform(
#     X_train[scaling_features]
# )

# X_test[scaling_features] = scaler.transform(
#     X_test[scaling_features]
# )


# # 22. Check Class Distribution Before SMOTE
# print("\nBefore SMOTE:")
# print(y_train.value_counts())


# # 23. Apply SMOTE on Training Data Only
# smote = SMOTE(random_state=42)

# X_train_balanced, y_train_balanced = smote.fit_resample(
#     X_train,
#     y_train
# )


# # 24. Check Class Distribution After SMOTE
# print("\nAfter SMOTE:")
# print(y_train_balanced.value_counts())


# # 25. Visualize Before and After SMOTE
# fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# sns.countplot(x=y_train, ax=axes[0])
# axes[0].set_title('Before SMOTE')

# sns.countplot(x=y_train_balanced, ax=axes[1])
# axes[1].set_title('After SMOTE')

# plt.tight_layout()
# plt.show()


# # 26. High-Risk Patient Persona
# high_risk_patient = {
#     'Age': 70,
#     'Gender': 'Male',
#     'Hypertension': 1,
#     'Heart Disease': 1,
#     'Average Glucose Level': 190,
#     'BMI': 32,
#     'Smoking Status': 'Formerly smoked'
# }

# print("\nHigh-Risk Patient Persona:")

# for feature, value in high_risk_patient.items():
#     print(f"{feature}: {value}")


# # 27. Final Dataset Information
# print("\nFinal Results:")
# print("Balanced Training Shape:", X_train_balanced.shape)
# print("Testing Shape:", X_test.shape)

# print("\nFinal Training Distribution:")
# print(y_train_balanced.value_counts())

# print("\nTesting Distribution:")
# print(y_test.value_counts())


# # 28. Save Cleaned Dataset
# df.to_csv('cleaned_stroke_dataset.csv', index=False)

# print("\nCleaned dataset saved successfully!")
