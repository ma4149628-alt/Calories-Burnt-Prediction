import os
import tkinter as tk
from tkinter import ttk, messagebox
import joblib
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, 'best_model.joblib')
FEATURE_COLUMNS = ['Gender', 'Age', 'Height', 'Weight', 'Duration', 'Heart_Rate', 'Body_Temp']

# Load the winning model saved by Member 7
model = joblib.load(MODEL_PATH)


def predict_calories(gender_text, age, height, weight, duration, heart_rate, body_temp):
    gender_num = 1 if gender_text.strip().lower() == 'male' else 0
    input_df = pd.DataFrame([[
        gender_num,
        float(age),
        float(height),
        float(weight),
        float(duration),
        float(heart_rate),
        float(body_temp),
    ]], columns=FEATURE_COLUMNS)
    pred = model.predict(input_df)[0]
    return max(0.0, round(float(pred), 2))


def create_app():
    root = tk.Tk()
    root.title('Calories Burnt Predictor')
    root.geometry('420x460')
    root.resizable(False, False)

    tk.Label(root, text='Calories Burnt Prediction', font=('Arial', 16, 'bold')).pack(pady=(15, 5))
    tk.Label(root, text='Enter workout details below', font=('Arial', 10), fg='gray').pack(pady=(0, 12))

    frame = tk.Frame(root)
    frame.pack(pady=5, padx=25, fill='x')

    # Gender dropdown
    tk.Label(frame, text='Gender:', font=('Arial', 11)).grid(row=0, column=0, sticky='w', pady=7)
    gender_var = tk.StringVar(value='male')
    gender_box = ttk.Combobox(
        frame, textvariable=gender_var, values=['male', 'female'], state='readonly', width=18
    )
    gender_box.grid(row=0, column=1, pady=7, padx=(10, 0))

    # Numeric input fields
    fields = [
        ('Age (years):', '25'),
        ('Height (cm):', '175'),
        ('Weight (kg):', '70'),
        ('Duration (min):', '20'),
        ('Heart Rate (bpm):', '95'),
        ('Body Temp (°C):', '40.2'),
    ]
    entries = {}
    for i, (label_text, default_val) in enumerate(fields, start=1):
        tk.Label(frame, text=label_text, font=('Arial', 11)).grid(row=i, column=0, sticky='w', pady=7)
        entry = tk.Entry(frame, width=21, font=('Arial', 10))
        entry.insert(0, default_val)
        entry.grid(row=i, column=1, pady=7, padx=(10, 0))
        entries[label_text] = entry

    result_label = tk.Label(
        root, text='Predicted Calories: --', font=('Arial', 13, 'bold'), fg='darkgreen'
    )
    result_label.pack(pady=16)

    def on_predict():
        try:
            calories = predict_calories(
                gender_var.get(),
                entries['Age (years):'].get(),
                entries['Height (cm):'].get(),
                entries['Weight (kg):'].get(),
                entries['Duration (min):'].get(),
                entries['Heart Rate (bpm):'].get(),
                entries['Body Temp (°C):'].get(),
            )
            result_label.config(text=f'Predicted Calories: {calories:.2f} kcal')
        except ValueError:
            messagebox.showerror('Invalid Input', 'Please enter valid numbers in all fields.')

    predict_btn = tk.Button(
        root,
        text='Predict Calories',
        command=on_predict,
        bg='#2e7d32',
        fg='white',
        font=('Arial', 11, 'bold'),
        width=20,
        pady=4,
    )
    predict_btn.pack(pady=5)

    return root, gender_var, entries, result_label, predict_btn


if __name__ == '__main__':
    app_root, *_ = create_app()
    app_root.mainloop()
