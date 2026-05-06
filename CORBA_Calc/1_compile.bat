@echo off
set JAVA_HOME=C:\Program Files\Eclipse Adoptium\jdk-8.0.482.8-hotspot
set PATH=%JAVA_HOME%\bin;%PATH%

echo Generating IDL files...
idlj -fall CalcApp.idl

echo Compiling Java code...
javac *.java CalcApp/*.java CalcApp/CalcPackage/*.java

echo Compilation complete!
pause
