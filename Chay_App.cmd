@echo off
chcp 65001 >nul
title AI Log File Splitter - Khởi Động
echo ========================================================
echo       KHOI DONG HE THONG AI LOG FILE SPLITTER
echo ========================================================
echo.
echo [1/2] Dang kiem tra va cai dat cac thu vien can thiet...
pip install streamlit pandas xlsxwriter openpyxl >nul 2>&1
echo.
echo [2/2] Thu vien da san sang. Dang khoi dong ung dung web...
echo Vui long doi trong giay lat, trinh duyet se tu dong mo!
echo.
streamlit run app.py
pause
