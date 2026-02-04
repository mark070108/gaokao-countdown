import http.server
import socketserver
import mimetypes
import os
import sys

# 设置端口
PORT = 8081

# 确保 MIME 类型正确 (解决 Windows 下可能将 .js 识别为 text/plain 导致浏览器拦截的问题)
mimetypes.init()
mimetypes.add_type('application/javascript', '.js')
mimetypes.add_type('text/css', '.css')
mimetypes.add_type('image/svg+xml', '.svg')

class CustomHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # 添加 CORS 头，防止跨域问题
        self.send_header('Access-Control-Allow-Origin', '*')
        # 禁用缓存，确保修改立即生效
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()

    def guess_type(self, path):
        # 强制修正 JS 文件的 MIME 类型
        base, ext = os.path.splitext(path)
        if ext.lower() == '.js':
            return 'application/javascript'
        return super().guess_type(path)

# 切换到脚本所在目录
os.chdir(os.path.dirname(os.path.abspath(__file__)))

print(f"---------------------------------------------------")
print(f" 服务已启动")
print(f" 端口: {PORT}")
print(f" 正在运行目录: {os.getcwd()}")
print(f"---------------------------------------------------")

try:
    with socketserver.TCPServer(("", PORT), CustomHandler) as httpd:
        print(f"服务运行中... 按 Ctrl+C 停止")
        httpd.serve_forever()
except OSError as e:
    print(f"错误: 端口 {PORT} 被占用。请关闭其他占用该端口的窗口。")
except KeyboardInterrupt:
    print("\n服务已停止")
