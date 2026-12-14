<div align="center">

<img src="https://avatars.githubusercontent.com/u/64623792?v=4&amp;s=264" width="128" alt="Alervery 的 GitHub 头像" />

# Alervery

**简体中文** · [English](https://github.com/Alervery/Alervery/blob/main/README.en.md)

**AI 应用 / 数据工具 / 个人项目**

喜欢折腾 AI、多端应用与数据可视化，把日常需求做成能用的小工具。

[GitHub](https://github.com/Alervery) · [公开仓库](https://github.com/Alervery?tab=repositories) · [联系我](#-联系我)

</div>

---

### 👋 关于我

- 🧩 做一些 Web、浏览器扩展和 Android 小项目，关注实际使用体验。
- 🧠 使用 Codex 等工具协作开发，持续学习 AI 接口与 Agent 技能。
- 📊 折腾数据接口、图表和自动化，也整理使用文档与发布版本。
- 🌐 围绕串流与跨设备远程访问，研究路由远程挂载方案，积累设备配置、组网与连通性排查经验。
- 🗄️ 对系统安全与攻防演练保持长期兴趣，协议与流量分析、二进制与移动端的静态分析、远程串流链路的延迟与拥塞调优、模型鲁棒性研究、边界测试
  
### 🧰 技术栈

<p>
  <img src="./assets/python.svg" alt="Python" />
  <img src="./assets/typescript.svg" alt="TypeScript" />
  <img src="./assets/react.svg" alt="React" />
  <img src="./assets/fastapi.svg" alt="FastAPI" />
  <img src="./assets/android.svg" alt="Android" />
  <img src="./assets/git.svg" alt="Git" />
</p>

### 🚀 主要长期项目

<details>

<summary>RadarWeb 个人量化行情数据可视化工作台（私有）</summary>

围绕 A 股盘中观察与复盘，把市场业务、数据工程、前后端开发、复杂图表与 AI 辅助、策略编写、极速实盘交易、策略回测研究整合到同一套多模块工作台中。

- **界面与功能**：高密度看盘布局，涵盖情绪与连板梯队、板块轮动与资金宽度、个股分时与 K 线、历史快照与复盘、风险提示、消息推送和 AI 辅助分析。
- **技术栈**：React、TypeScript、Tailwind CSS、Zustand；Python、FastAPI、SQLite；ECharts、Lightweight Charts，以及 REST / WebSocket 通信。
- **设计思路**：前端组织图表联动与工作区状态；后端按数据适配、聚合计算和接口分层，通过缓存与后台任务协调多来源数据，并区分实时、历史、过期和缺失状态。持续处理功能迭代、性能、数据一致性与回归验证。

基于第三方数据源的授权与版权边界，以及金融平台合规方面的考虑，目前仅公开功能、界面与技术设计概览，**源码及数据不对外开放**。
</details>

**近期开源项目**

| 项目 | 语言 | 简介 |
| :--- | :--- | :--- |
| [绊代酱 Bindai](https://github.com/Alervery/bindai) | TypeScript / Java | 基于 BibiGPT-v1 二次开发的 AI 视频学习工具，提供浏览器扩展与 Android App。 |
| [TdxQuant_skill](https://github.com/Alervery/TdxQuant_skill) | Python / Markdown | 通达信 TdxQuant 接口的 Agent 技能、文档与示例整理。 |
| <img src="https://raw.githubusercontent.com/Alervery/qinglan/main/public/assets/qinglan-icon.png" width="22" alt="qinglan" /> [青岚 Qinglan](https://github.com/Alervery/qinglan) | TypeScript / Java / Electron | PC 与 Android 共用的学习罗盘；本地资料、自配 AI、透明悬浮盘，保留开源算法来源。 |
| <img src="https://raw.githubusercontent.com/Alervery/uviewer-android/main/docs/images/app-icon.svg" width="22" alt="uviewer-android" /> [Uviewer Android](https://github.com/Alervery/uviewer-android) | C++ / Java | 基于 YOUYOU-Remote-ns 的 Android x86_64 适配；原生输入、MediaCodec 与 AAudio。 |

<details>

<summary>还有一些在折腾的（点开）</summary>

- <img src="https://raw.githubusercontent.com/Alervery/mouse-speed-switcher/main/docs/images/app-icon.png" width="22" alt="mouse-speed-switcher" /> **[鼠标速度切换器](https://github.com/Alervery/mouse-speed-switcher)**：Rust / Win32，XInput 鼠标移动、速度曲线与可配置启动器。
- <img src="https://raw.githubusercontent.com/Alervery/headset-hotkey/main/docs/images/app-icon.svg" width="22" alt="headset-hotkey" /> **[耳机热键工具](https://github.com/Alervery/headset-hotkey)**：C# / Windows 原生接口，媒体键映射与本地诊断；实际耳机联动仍待确认。
- 🖥️ **[DesktopGrid 桌面图标调节](https://github.com/Alervery/DesktopGrid)** 可单独调整 Windows 桌面图标的横向间距、纵向间距和大小，支持预览和恢复初始设置。[下载免安装版](https://github.com/Alervery/DesktopGrid/releases/latest/download/DesktopGrid.exe)
- <img src="https://raw.githubusercontent.com/Alervery/gpt-mini-personal-patches/main/docs/images/app-icon.png" width="22" alt="gpt-mini-personal-patches" /> **[GPT Mini 改造补丁](https://github.com/Alervery/gpt-mini-personal-patches)**：基于 CoimgRain 上游，项目分页、折叠屏侧栏与回滚；采用上游非商业源码许可。  
- 远程串流 / 远程桌面类产品的协议与二进制分析，并用一套架构级复刻做交叉验证。
- 传输层调优实验：起手带宽、拥塞与码率自适应、弱网容错策略的对比。
- 加密与鉴权实现阅读：握手、密钥协商、证书校验链路，从工程实现角度看协议。

- **[Miniqmt-skill](https://github.com/Alervery/Miniqmt-skill)**：Fork 自 [xiaxiaoqian/miniqmt-skill](https://github.com/xiaxiaoqian/miniqmt-skill)，用于学习 MiniQMT / XtQuant。

</details>

### 📊 GitHub 数据

<details>
<summary>查看公开仓库与语言概览</summary>

<p align="center">
  <img src="./assets/github-overview.svg" width="420" alt="公开仓库概览" />
  <img src="./assets/languages.svg" width="420" alt="公开仓库主要语言概览" />
</p>

<sub>公开数据快照；语言仅统计已标注主要语言的仓库，包含 Fork。<a href="https://github.com/Alervery">查看公开活动</a></sub>

</details>

### 📮 联系我

- 🐙 GitHub：[@Alervery](https://github.com/Alervery)
- 💬 项目问题与建议，欢迎在对应公开仓库的 Issues 中交流。
