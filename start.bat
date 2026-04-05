@echo off

:: PDF OCR 增强工具启动脚本
echo ====================================
echo PDF OCR 增强工具
echo ====================================
echo 
echo 1. 安装依赖
echo 2. 处理单个PDF文件
echo 3. 批量处理PDF文件
echo 4. 退出
echo 

set /p choice=请选择操作: 

if "%choice%"=="1" goto install
if "%choice%"=="2" goto single
if "%choice%"=="3" goto batch
if "%choice%"=="4" goto exit

:install
echo 正在安装依赖...
pip install -r requirements.txt
echo 依赖安装完成！
pause
goto menu

:single
echo 请输入输入PDF文件路径:
set /p input_pdf=
echo 请输入输出PDF文件路径:
set /p output_pdf=
echo 请选择语言 (chi_sim, eng, chi_sim+eng):
set /p language=
echo 请选择增强级别 (low, medium, high):
set /p enhance_level=

python main.py single --input "%input_pdf%" --output "%output_pdf%" --language "%language%" --enhance "%enhance_level%"
pause
goto menu

:batch
echo 请输入输入目录:
set /p input_dir=
echo 请输入输出目录:
set /p output_dir=
echo 请选择语言 (chi_sim, eng, chi_sim+eng):
set /p language=
echo 请选择增强级别 (low, medium, high):
set /p enhance_level=

python main.py batch --input "%input_dir%" --output "%output_dir%" --language "%language%" --enhance "%enhance_level%"
pause
goto menu

:exit
echo 退出工具...
exit

:menu
echo.
echo ====================================
echo PDF OCR 增强工具
echo ====================================
echo 
echo 1. 安装依赖
echo 2. 处理单个PDF文件
echo 3. 批量处理PDF文件
echo 4. 退出
echo 

set /p choice=请选择操作: 

if "%choice%"=="1" goto install
if "%choice%"=="2" goto single
if "%choice%"=="3" goto batch
if "%choice%"=="4" goto exit
