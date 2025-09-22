
# Creativa Flask Project (auto-generated)

هذا مشروع Flask مُحول من Jupyter Notebook ليُسهّل تجربة المشروع وتسليمه للدكتور.

## بنية المجلد
/mnt/data/Creativa_Flask_Project/
  app.py
  data/                # ضع هنا train.csv, test.csv, sample_submission.csv إن وجدت
  uploads/             # تُخزن الملفات المرفوعة وملف submission الناتج هنا
  static/
    css/
    plots/
  templates/
  requirements.txt

## طريقة التشغيل محلياً (بيئة Python)
1. أنشئ virtualenv ونشطها:
   python -m venv venv
   source venv/bin/activate   # على ويندوز: venv\Scripts\activate
2. ثبّت المتطلبات:
   pip install -r requirements.txt
3. ضع `train.csv` داخل مجلد `data/` (لو عايز EDA وتنبؤ حقيقي).
4. شغّل التطبيق:
   python app.py
5. افتح المتصفح على http://127.0.0.1:5000

## ملاحظة
- التطبيق يستخدم نهج متدرّج: لو كانت مكتبات scikit-learn متاحة، سيحاول بناء نموذج RandomForest صغير (للتجربة فقط). وإلا سيستخدم تقديرًا بسيطًا (median) لتوليد ملف submission.
- يمكنك تعديل `app.py` لإجراء التدريب الكامل الموجود في الـ Notebook إذا أردت، لكن تأكد من تثبيت كل المتطلبات الإضافية (LightGBM, Keras, ...).
