@echo off
echo

REM 1. 
if not exist "C:\CyberIsGood" (
    mkdir "C:\CyberIsGood"
    echo Created C:\CyberIsGood\
) else (
    echo Directory already exists
)

REM 2. 
copy "%~dp0client.py" "C:\CyberIsGood\" /Y

echo Client copied successfully!
pause
