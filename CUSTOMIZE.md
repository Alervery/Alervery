# 主页维护

## 头像

README 引用当前 GitHub 账号的头像，不另外上传或设置头像。账号头像由本人维护，主页稿沿用本人已设置的图片。

## 调整介绍

主要内容集中在根目录 `README.md`，按“关于我、技术栈、正在学习、近期开源项目、GitHub 数据、联系我”六个模块组织。

近期开源项目只列公开作品。正在学习、补充项目和 GitHub 数据默认折叠；不展示 Star、排名或工作经历长文。

## 在 GitHub 网页上修改

打开 [编辑主页正文](https://github.com/Alervery/Alervery/edit/main/README.md)，修改文字或项目表格。可先点 Preview 查看排版，再点 Commit changes 并确认保存，概况页就会使用新的 README。

日常修改入口是 `Alervery/Alervery` 仓库根目录的 `README.md`，也可以从文件页的铅笔按钮进入。更改正文不会修改 GitHub 账号头像。

## 技术标签

标签是本仓库内的 SVG 文件。修改 `tools/build_badges.py` 后运行它，即可重新生成。不依赖外部统计或徽章服务。

## 更新数据图卡

运行 `python tools/update_stats.py`。脚本只读取 GitHub 公开数据，不使用令牌；生成本仓库内的图卡和快照，不包含 Star 数据。
