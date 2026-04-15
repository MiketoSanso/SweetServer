@echo off
cd /d D:\Repositories\Python\SweetBase\Server
uvicorn main:app --reload --port 8000
pause