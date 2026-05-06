@echo off
set JAVA_HOME=C:\Program Files\Eclipse Adoptium\jdk-8.0.482.8-hotspot
set PATH=%JAVA_HOME%\bin;%PATH%

echo Starting Naming Service (orbd) in a new window...
start "Naming Service" orbd -ORBInitialPort 1050

echo Waiting a second for orbd to start...
timeout /t 2 /nobreak > nul

echo Starting Calculator Server...
java CalcServer -ORBInitialPort 1050 -ORBInitialHost localhost
pause
