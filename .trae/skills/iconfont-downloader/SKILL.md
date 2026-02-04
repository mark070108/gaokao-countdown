---
name: iconfont-downloader
description: 根据中文图标名称搜索 iconfont，下载图标到 Project-name 目录，并整理 MD 文档记录地址。当用户需要下载小程序图标或搜索图标时调用。
---

# Iconfont Downloader

此技能用于根据中文图标名称（如“首页”）搜索 iconfont，下载图标并记录相关信息。

## 流程 (Workflow)

1.  **搜索 (Search)**:
    *   根据用户提供的中文名称，使用搜索引擎（如 `WebSearch`）在 iconfont 或相关图库中搜索图标。
    *   关键词示例: `site:iconfont.cn 首页 icon png` 或 `首页 icon png download url`。

2.  **获取链接 (Extract URL)**:
    *   从搜索结果中找到可用的 PNG 或 SVG 下载链接。
    *   优先选择免登录即可下载的链接（如 flaticon 等公开源作为备选，如果 iconfont 限制较多）。

3.  **下载 (Download)**:
    *   确保目录 `Project-name/icons` 存在 (使用 `mkdir -p Project-name/icons`)。
    *   使用 `curl` 或 `wget` 下载图片。
    *   文件名保存为中文名称，例如 `Project-name/icons/首页.png`。

4.  **整理文档 (Log)**:
    *   检查 `Project-name/icons_log.md` 是否存在。
    *   将图标信息追加到 Markdown 表格中。
    *   格式: `| 图标名称 | 下载地址 | 本地路径 |`

## 示例 (Example)

**用户**: "下载一个‘个人中心’图标"

**Agent 执行**:
1.  调用 `WebSearch` 搜索 "个人中心 icon png"。
2.  找到链接 `https://example.com/user.png`。
3.  执行 `mkdir -p Project-name/icons`。
4.  执行 `curl -o "Project-name/icons/个人中心.png" "https://example.com/user.png"`。
5.  读取或创建 `Project-name/icons_log.md`。
6.  追加 `| 个人中心 | https://example.com/user.png | Project-name/icons/个人中心.png |`。
