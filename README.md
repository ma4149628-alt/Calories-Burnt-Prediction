# Calories Burnt Prediction

This project estimates calories burned during exercise from gender, age, height, weight, exercise duration, heart rate and body temperature. Five regression models are compared before the selected model is used in a Tkinter desktop app.

## Run locally

Use Python 3 with Tkinter installed. From the repository root, run

~~~sh
python -m pip install pandas numpy scikit-learn matplotlib seaborn joblib nbformat jupyter
python -m jupyter notebook
~~~

Copy the original course file `requirements/calories.csv` into `01_Data_Cleaning_EDA/` as `calories.csv`. The raw data is not included in this public repository.

Run each notebook from its own directory, top to bottom. Start with the raw dataset in step 1. Steps 2–6 each read the cleaned CSV and write model.joblib and results.json. Step 7 reads those files, saves best_model.joblib and writes gui_app.py in its own directory. These generated files can be recreated locally.

1. [Data Cleaning EDA](01_Data_Cleaning_EDA/Data_Cleaning_EDA.ipynb)
2. [Linear Regression](02_Linear_Regression/Linear_Regression.ipynb)
3. [Decision Tree](03_Decision_Tree/Decision_Tree.ipynb)
4. [SVR](04_SVR/SVR.ipynb)
5. [Random Forest](05_Random_Forest/Random_Forest.ipynb)
6. [Gradient Boosting](06_Gradient_Boosting/Gradient_Boosting.ipynb)
7. [Comparison GUI](07_Comparison_GUI/Comparison_GUI.ipynb)

After step 7, launch the interface from the repository root.

~~~sh
python 07_Comparison_GUI/gui_app.py
~~~

## Test results

The figures below come from the original saved runs. Lower RMSE and MAE mean smaller prediction errors in calories.

| Model | RMSE | MAE | R² |
| --- | ---: | ---: | ---: |
| SVR | 0.4394 | 0.3059 | 0.99995 |
| Gradient Boosting | 1.6802 | 1.1944 | 0.9993 |
| Random Forest | 2.6724 | 1.705 | 0.99823 |
| Decision Tree | 5.205 | 3.4157 | 0.99329 |
| Linear Regression | 11.4889 | 8.4415 | 0.96729 |
