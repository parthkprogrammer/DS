@echo off
set JAVA_HOME=C:\Program Files\Eclipse Adoptium\jdk-8.0.482.8-hotspot
set PATH=%JAVA_HOME%\bin;%PATH%

echo Starting Calculator Client...
java CalcClient -ORBInitialPort 1050 -ORBInitialHost localhost
pause
