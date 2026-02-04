# 部署到 GitHub Pages（支持异地手机访问/安装）

这个项目是纯静态站点（HTML + JS + PWA），部署到 GitHub Pages 后会获得一个公网 HTTPS 地址，手机和电脑不在同一 Wi‑Fi 也能访问，并且可以“添加到主屏幕/安装应用”。  

## 1. 准备一个 GitHub 仓库

1. 登录 GitHub，新建一个仓库（例如：`gaokao-countdown`）
2. 不要勾选导入 README（本地已经有文件）

## 2. 把本地代码推到 GitHub

在本机打开 PowerShell，进入项目根目录（包含 `Project-name/` 和 `.github/` 的目录），执行：

```bash
cd d:\Project-name\guoli

git init
git add .
git commit -m "deploy: gaokao countdown"

git branch -M main
git remote add origin https://github.com/<mark070108>/<gaokao-countdown>.git
git push -u origin main
```

如果你之前已经有仓库，跳过 `git init` / `remote add`，只需要 `git add .`、`git commit`、`git push`。

## 3. 开启 Pages（用 GitHub Actions 部署）

1. 打开 GitHub 仓库页面 → Settings → Pages
2. Build and deployment 选择：GitHub Actions
3. 稍等 1~2 分钟，Actions 会自动部署（工作流文件在 `.github/workflows/deploy-pages.yml`）

部署成功后，你会在 Pages 页面看到站点地址，例如：

`https://<你的用户名>.github.io/<你的仓库名>/`

## 4. 手机上安装（PWA）

### 安卓（Chrome/Edge）
- 打开站点地址
- 右上角菜单 → “安装应用”/“添加到主屏幕”

### iPhone（Safari）
- 用 Safari 打开站点地址
- 分享按钮 → “添加到主屏幕”

## 5. 更新版本（以后怎么发新版本）

1. 本地修改完代码后：
```bash
git add .
git commit -m "update"
git push
```
2. GitHub Actions 会自动重新部署

提示：如果手机端还显示旧版本，删除桌面图标（卸载）后重新安装，或清理站点数据再打开。

