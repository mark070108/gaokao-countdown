import os
import urllib.request
import ssl

# Create assets directory
base_dir = r"D:\Project-name\guoli\Project-name\countdown"
assets_dir = os.path.join(base_dir, "assets")
if not os.path.exists(assets_dir):
    os.makedirs(assets_dir)

# Ignore SSL errors
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

urls = {
    "vue.js": "https://registry.npmmirror.com/vue/3.3.4/files/dist/vue.global.js",
    "dayjs.js": "https://registry.npmmirror.com/dayjs/1.11.10/files/dayjs.min.js",
    "dayjs-relative.js": "https://registry.npmmirror.com/dayjs/1.11.10/files/plugin/relativeTime.js",
    "dayjs-zh-cn.js": "https://registry.npmmirror.com/dayjs/1.11.10/files/locale/zh-cn.js",
    "lunar.js": "https://registry.npmmirror.com/lunar-javascript/1.6.12/files/lunar.js",
    "html2canvas.js": "https://registry.npmmirror.com/html2canvas/1.4.1/files/dist/html2canvas.min.js",
    "tailwind.js": "https://cdn.tailwindcss.com",
}

print("Downloading assets...")
for name, url in urls.items():
    file_path = os.path.join(assets_dir, name)
    try:
        print(f"Downloading {name} from {url}...")
        # Add headers to mimic browser
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, context=ctx) as response:
            content = response.read()
            with open(file_path, "wb") as f:
                f.write(content)
        print(f"Success: {name}")
    except Exception as e:
        print(f"Failed to download {name}: {e}")
