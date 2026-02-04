@echo off
echo 正在启动倒数日局域网服务...
echo.
echo 请确保您的手机和电脑连接的是同一个 Wi-Fi。
echo.
echo ---------------------------------------------------
echo 请在手机浏览器中输入以下地址之一：
echo.
ipconfig | findstr /i "ipv4"
echo.
echo 端口号: 8081
echo ---------------------------------------------------
echo.
echo 按任意键关闭服务...
echo.

:: 启动 Python 自定义服务器 (解决 MIME 类型问题)
start "" "http://localhost:8081"
python server.py

pause
