import os
import pandas as pd
import numpy as np
from flask import Flask, render_template, request, redirect, url_for, flash
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

app = Flask(__name__)
app.secret_key = 'dev-secret'

# تحميل بيانات التدريب
def load_train():
    try:
        return pd.read_csv('data/train.csv')
    except:
        return None

# الأعمدة المطلوبة للتنبؤ
required_cols = ['OverallQual','GrLivArea','GarageCars','TotalBsmtSF','FullBath','HouseAgeAtSale']

# تجهيز موديل مبدئي عند تشغيل السيرفر إذا البيانات موجودة
train = load_train()
if train is not None and 'SalePrice' in train.columns:
    # حساب HouseAgeAtSale
    if 'YearBuilt' in train.columns and 'YrSold' in train.columns:
        train['HouseAgeAtSale'] = train['YrSold'] - train['YearBuilt']
    else:
        train['HouseAgeAtSale'] = 0  # قيمة افتراضية لو الأعمدة مش موجودة

    X_train = train[required_cols].copy()
    y_train = train['SalePrice']
    X_train.fillna(X_train.median(), inplace=True)
    model = RandomForestRegressor(n_estimators=100, max_depth=10, random_state=42)
    model.fit(X_train, y_train)
else:
    model = None

@app.route('/')
def index():
    return render_template('predict.html', prediction=None)

@app.route('/predict_form', methods=['GET', 'POST'])
def predict_form():
    prediction = None
    if request.method == 'POST':
        try:
            user_input = {}
            for col in required_cols:
                val = request.form.get(col)
                if val is None or val.strip() == '':
                    flash(f"⚠️ الرجاء إدخال قيمة للعمود {col}")
                    return redirect(url_for('predict_form'))
                user_input[col] = [int(val)]

            X_user = pd.DataFrame(user_input)

            train = load_train()
            if train is None or 'SalePrice' not in train.columns:
                flash("⚠️ بيانات التدريب غير موجودة أو عمود SalePrice مفقود.")
                return redirect(url_for('index'))

            # حساب HouseAgeAtSale لو مستخدم قيم YearBuilt و YrSold
            if 'YearBuilt' in train.columns and 'YrSold' in train.columns:
                train['HouseAgeAtSale'] = train['YrSold'] - train['YearBuilt']

            # استخدام الأعمدة المطلوبة فقط
            X_train = train[required_cols].copy()
            y_train = train['SalePrice']

            # معالجة القيم المفقودة
            imputer = SimpleImputer(strategy='median')
            X_train_im = imputer.fit_transform(X_train)
            X_user_im = imputer.transform(X_user)

            # تدريب الموديل
            model = RandomForestRegressor(n_estimators=50, max_depth=8, random_state=42)
            model.fit(X_train_im, y_train.values)

            # التنبؤ
            prediction = model.predict(X_user_im)[0]

        except Exception as e:
            flash("حدث خطأ أثناء التنبؤ: " + str(e))
            return redirect(url_for('predict_form'))

    return render_template('predict.html', prediction=prediction)

if __name__ == '__main__':
    app.run(debug=True)
