@echo off
REM شغل Flask
start cmd /k "cd /d D:\Creativa_Flask_Project && python app.py"

REM انتظر 3 ثواني عشان Flask يقلع
timeout /t 3

REM شغل ngrok على بورت 5000
start cmd /k "ngrok http 5000"
