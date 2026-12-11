# 主页维护

[English](CUSTOMIZE.md) | **简体中文**

## 双语文档

`README.md` 使用英文，`README.zh-CN.md` 保留完整简体中文。两份文件顶部放语言链接。介绍、限制和链接变更时，两版一起更新。

自己的公开项目也采用这一约定。两版均保留上游署名和许可边界；Fork 保留上游文档与项目身份。

## 头像

README 引用当前 GitHub 账号的头像，不另外上传或设置头像。账号头像由本人维护，主页稿沿用本人已设置的图片。

## 调整介绍

主页包含关于我、技术栈、主要长期项目与公开作品、GitHub 数据、联系我。保留当前结构和简短项目表格。

近期开源项目只列公开作品。补充项目和 GitHub 数据默认折叠；不展示 Star、排名或工作经历长文。

RadarWeb 是私有项目，只公开功能与高层设计介绍，不加入应用源码、数据、凭据或私人部署信息。

## 在 GitHub 网页上修改

打开 [英文编辑页](https://github.com/Alervery/Alervery/edit/main/README.md) 或 [中文编辑页](https://github.com/Alervery/Alervery/edit/main/README.zh-CN.md)，修改文字或项目表格。可先点 Preview 查看排版，再点 Commit changes 并确认保存。概况页默认显示英文，顶部语言链接打开中文版。

两版都位于 `Alervery/Alervery` 仓库根目录，也可以从文件页的铅笔按钮进入。更改正文不会修改 GitHub 账号头像。

## 技术标签

标签是本仓库内的 SVG 文件。修改 `tools/build_badges.py` 后运行它，即可重新生成。不依赖外部统计或徽章服务。

## 更新数据图卡

运行 `python tools/update_stats.py`。脚本只读取 GitHub 公开数据，不使用令牌；生成本仓库内的图卡和快照，不包含 Star 数据。
