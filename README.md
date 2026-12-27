# ML coursework

Assignments from the **AI & Machine Learning diploma at Route Academy** (in progress). One end-to-end regression pipeline, plus practice in data cleaning, exploratory analysis, class imbalance handling and NumPy/pandas fundamentals.

| File | What it covers | Dataset | Runs as-is |
|---|---|---|---|
| [`01_student_performance_regression.py`](01_student_performance_regression.py) | Full regression pipeline: preprocessing, EDA, scaling, linear regression | Students Exam Scores (Extended), 30,641 rows | Yes |
| [`02_stroke_prediction.py`](02_stroke_prediction.py) | EDA, imputation, SMOTE for class imbalance, train/test split | Stroke Prediction Dataset, 5,110 rows | No, see note |
| [`03_assignment_4.py`](03_assignment_4.py) | Data cleaning: missing values, name splitting, filtering | Company employee data | No, see note |
| [`04_assignment_3.py`](04_assignment_3.py) | NumPy exercises: normalization, sorting, nearest value | Generated arrays | Partly |
| [`05_python_fundamentals.py`](05_python_fundamentals.py) | Python basics: functions, strings, lists, dicts | None | No, see note |

Note: files 02-05 are the submitted versions, with the answer code commented out at the top level (the way the assignments were handed in). Uncomment a block to run it.

---

## 01 — Student performance regression

**Goal:** predict a student's `MathScore` from demographic and school-related features.

**Dataset:** Students Exam Scores (Extended), 30,641 rows, 15 columns (including the CSV index), from Kaggle: <https://www.kaggle.com/datasets/desalegngeb/students-exam-scores>. Columns include `Gender`, `EthnicGroup`, `ParentEduc`, `LunchType`, `TestPrep`, `ParentMaritalStatus`, `PracticeSport`, `IsFirstChild`, `NrSiblings`, `TransportMeans`, `WklyStudyHours`, and the three scores.

**Method**
1. Drop `ReadingScore` and `WritingScore` along with the target, so the model cannot cheat by seeing another exam result from the same student.
2. 80/20 train/test split, `random_state=42`.
3. Separate imputers for categorical (constant fill) and numeric (median) columns.
4. `OneHotEncoder(handle_unknown='ignore')` on the ten categorical columns; `NrSiblings` stays numeric.
5. IQR check on `NrSiblings`: 238 rows at 7 siblings fall outside the fence, kept because they are valid family sizes.
6. `StandardScaler`, then `LinearRegression`.

**Result** (reproduced by running the script on the public dataset, `random_state=42`, 24,512 train / 6,129 test rows):

| Metric | Value |
|---|---|
| RMSE | 12.83 |
| R² | 0.291 |

The model explains about 29% of the variance in math scores, which is what a linear model over demographic features gets on this dataset. A tree-based model and feature engineering on `ParentEduc` would be the next step.

![Predicted vs actual math score](charts/predicted_vs_actual.png)

![Feature correlation with MathScore](charts/feature_correlation.png)

**Run it**

```bash
pip install pandas numpy scikit-learn matplotlib seaborn
# point the read_csv call at your local copy of the dataset
python 01_student_performance_regression.py
```

---

## 02 — Stroke prediction

**Dataset:** Stroke Prediction Dataset, 5,110 rows, from Kaggle: <https://www.kaggle.com/datasets/fedesoriano/stroke-prediction-dataset>.

**Method:** class distribution of `stroke`, categorical breakdowns (gender, work type, smoking status), removal of the single `Other` gender row, `bmi` median imputation, standard scaling, train/test split, then SMOTE applied to the training set only so the test set keeps the real class balance, with the before/after distribution plotted.

---

## 03 — Data cleaning

Median imputation for a skewed `Salary` column, zero fill for `Bonus`, splitting `Employee_Name` into first and last name columns, and filtering senior IT staff by department and years of experience.

---

## 04 — NumPy exercises

Min-max normalization, nearest value to a target with `argmin`, column-wise sorting and second largest per column, and random array construction.

---

## 05 — Python fundamentals

Functions, string handling, list and dict operations, and input validation from the first weeks of the course.

---

Coursework from the Route Academy AI & Machine Learning diploma. Datasets belong to their Kaggle publishers and are linked, not committed here.
