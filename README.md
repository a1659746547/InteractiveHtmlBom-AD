<div align="center">

<a href="https://pcb.kn21.xyz/">
  <img src="online/favicon.svg" alt="PCB 焊接助手 Logo" width="72" height="72" />
</a>

# PCB 焊接助手 · InteractiveHtmlBom-AD

**拖入 PCB 或 Gerber 文件，在浏览器一步打开交互式 BOM 与二维装配视图。**

定位元件 · 记录焊接进度 · 导出独立 HTML / Excel · 查看 Gerber 生产图层

<p>
  <a href="https://pcb.kn21.xyz/">
    <img src="https://img.shields.io/badge/在线体验-pcb.kn21.xyz-2563eb?style=for-the-badge&logo=googlechrome&logoColor=white" alt="在线体验" />
  </a>
  <a href="https://github.com/a1659746547/InteractiveHtmlBom-AD/stargazers">
    <img src="https://img.shields.io/github/stars/a1659746547/InteractiveHtmlBom-AD?style=for-the-badge&color=0ea5e9&label=Stars" alt="GitHub Stars" />
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/License-MIT-10b981?style=for-the-badge" alt="MIT License" />
  </a>
  <img src="https://img.shields.io/badge/Python-3.10%2B_%E9%9B%B6%E5%89%8D%E7%AB%AF%E4%BE%9D%E8%B5%96-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.10+" />
</p>

<p>
  <strong>简体中文</strong> ·
  <a href="README_EN.md">English</a> ·
  <a href="https://pcb.kn21.xyz/">在线使用</a> ·
  <a href="#-本地预览与开发">本地运行</a> ·
  <a href="online/DEPLOYMENT.md">部署指南</a> ·
  <a href="docs/altium-exporter.md">AD 脚本导出</a> ·
  <a href="https://github.com/a1659746547/InteractiveHtmlBom-AD/issues">反馈问题</a>
</p>

</div>

---

## ✨ 界面预览

> 交互式 BOM 与双面板图联动定位、实时记录焊接进度，支持桌面、平板与手机端自适应布局。

<p align="center">
  <img src="docs/assets/viewer-demo.png" alt="PCB 焊接助手交互式 BOM 与双面装配视图" width="100%" />
</p>

<details>
<summary><strong>点击查看首页界面（支持浅色 / 柔光 / 蓝灰 / 护眼绿 / 夜间模式，随 GitHub 主题自动切换预览）</strong></summary>
<br />
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/home-dark.png" />
    <source media="(prefers-color-scheme: light)" srcset="docs/assets/home-light.png" />
    <img src="docs/assets/home-light.png" alt="PCB 焊接助手首页" width="100%" />
  </picture>
</p>
</details>

---

## 🎯 核心特性

<table>
  <tr>
    <td width="33%" valign="top">
      <h3>⚡ 免安装 · 本地解析</h3>
      <p>无需打开厚重的 EDA 软件，浏览器直接解析主流 PCB 与 Gerber 文件，常规解析完全在本地内存完成，保护设计隐私。</p>
    </td>
    <td width="33%" valign="top">
      <h3>🎯 专为手焊与装调打造</h3>
      <p>位号查找、条件筛选、分组/明细切换、正面/背面/双面联动高亮，滚动时搜索栏与表头始终吸顶，一键跳转上/下一个未焊元件。</p>
    </td>
    <td width="33%" valign="top">
      <h3>📦 分享导出 · 私有部署</h3>
      <p>支持导出 Excel / CSV BOM 及携带焊接进度的离线 HTML；可选轻量 Python 后端提供加密直链分享、公共聊天室、反馈与后台统计。</p>
    </td>
  </tr>
</table>

- **多格式与压缩包直读**：支持单个文件、普通 `.zip` 及多板工程（可在弹窗中选择目标 PCB）。
- **Gerber 生产图层工作区**：支持分层显隐、图层叠加、置顶当前选中层、测距与同层图形连通高亮。
- **多端与个性化体验**：内置 5 套主题（浅色 / 柔光 / 蓝灰 / 护眼绿 / 夜间）、自定义强调色与 10 国语言，首屏零主题闪烁。
- **保留原 AD 脚本工具**：本项目由 Altium Designer 导出脚本发展而来，仓库继续保留 [`InteractiveHtmlBom.PrjScr`](InteractiveHtmlBom.PrjScr) 与完整 [AD 脚本使用说明](docs/altium-exporter.md)。

---

## 📂 支持的软件与格式

| 软件 / 格式 | 文件扩展名 | 能力与边界 |
| :--- | :--- | :--- |
| **Altium Designer** | `.PcbDoc` | 交互式 BOM 与二维装配查看（兼容非铜皮阻焊焊盘、旧版文字与大半径圆弧板框） |
| **KiCad** | `.kicad_pcb` | 交互式 BOM 与二维装配查看 |
| **立创 EDA 专业版** | `.eprj2` / `.epro` / `.epro2` | 读取 V2 / V3 完整工程，支持多 PCB 选择 |
| **立创 EDA 标准版** | `.json` | PCB 源工程文件（非原理图 JSON） |
| **PADS Layout ASCII** | `.asc` | ASCII 装配预览（原生二进制 `.pcb` 请先在 PADS 中导出 ASCII） |
| **Gerber / Excellon** | `.gbr` / `.gtl` / `.gbl` / `.drl` 等 | 生产图层查看、测量与同层连通高亮（不含 BOM 与元件型号） |
| **普通 ZIP 压缩包** | `.zip` | 自动识别包内受支持的 PCB 或 Gerber 文件（不支持加密 ZIP、RAR、7z） |

> [!NOTE]
> 本工具面向手工焊接与装配核对预览。3D 模型、部分覆铜/内层铜及特殊自定义焊盘存在展示限制，生产与关键检验请以原始 EDA 工程为准；Gerber 同层连通高亮不等同于跨层完整电气网络。

---

## 🧭 选择使用方式

| 方式 | 适合场景 | 入口 |
| :--- | :--- | :--- |
| **在线版** | 直接打开 PCB / Gerber，零配置即用 | [pcb.kn21.xyz](https://pcb.kn21.xyz/) |
| **本地运行 / 自部署** | 内网离线使用、二次开发或部署到自有服务器 | [`online/`](online/) · [部署说明](online/DEPLOYMENT.md) |
| **Altium Designer 脚本** | 直接在 AD 软件内部一键导出离线 HTML BOM | [`InteractiveHtmlBom.PrjScr`](InteractiveHtmlBom.PrjScr) · [脚本教程](docs/altium-exporter.md) |

---

## 🏗 架构与数据流

```mermaid
flowchart LR
    U["PCB / Gerber / ZIP 文件"] --> B["浏览器本地解析 Worker\n(无上传 · 内存处理)"]
    B --> V1["交互式 BOM + 双面板图\n(搜索吸顶 · 进度保存 · 导出 HTML/CSV)"]
    B --> V2["Gerber 图层工作区\n(叠加 · 测量 · 同层高亮)"]
    V1 -. "可选：生成分享链接" .-> S1["share_server.py\n(有效期 + 访问密码)"]
    V1 -. "可选：反馈 / 聊天" .-> S2["feedback_server.py\nchat_server.py"]
    V1 -. "可选：使用统计与失败排查" .-> S3["analytics_server.py\n(/stats/ 网页登录管理后台)"]
```

---

## 🚀 本地预览与开发

只需 **Python 3.10+**，**零 `npm` / 零第三方前端构建依赖**：

```sh
git clone https://github.com/a1659746547/InteractiveHtmlBom-AD.git
cd InteractiveHtmlBom-AD
python online/start_local.py
```

启动后访问 `http://127.0.0.1:8883/`。本地运行数据隔离保存在 `online/.local-data/`，不连接任何生产服务。

### 修改源码与测试

页面已完成预构建，日常使用可直接启动。修改 `online/src/` 下的前端模板或脚本后，运行：

```sh
python online/build.py                                       # 重新构建 online/index.html 与 online/gerber.html
python online/build.py --check                               # 校验源码与成品完全一致
python -m unittest discover -s online/tests -p "test_*.py"   # 运行全套隔离回归测试
```

生产环境服务器部署（Nginx 路由、systemd 服务与权限隔离）请参阅 [`online/DEPLOYMENT.md`](online/DEPLOYMENT.md)。**切勿将整个仓库目录直接暴露为公开网站根目录。**

---

## 📑 更多说明

<details>
<summary><strong>目录结构</strong></summary>

```text
online/                    在线版完整源码：页面、可选后端、配置模板与测试
  src/index/               PCB 解析、导入、外观主题、分享、反馈、聊天、统计等模块
  src/gerber/              Gerber 解析、图层工作区与测量脚本
  src/*.template.html      页面结构与样式模板
  analytics/               管理后台（/stats/ 网页登录、访问概览、失败排查与 7 天样本管理）
  tests/                   基于临时目录与合成数据的全套隔离测试
  build.py                 零依赖页面构建与一致性校验脚本
docs/                      AD 脚本导出说明、截图资源与第三方许可说明
core/ ecad/ dist/ web/     原 Altium Designer 脚本与导出查看器资源
Initialize.bat             原 AD 脚本初始化入口
InteractiveHtmlBom.PrjScr  原 AD 脚本工程文件
```

</details>

<details>
<summary><strong>隐私与数据处理边界</strong></summary>

- **常规解析在浏览器本地完成**，解析成功的文件不会上传到服务器。
- **直链分享**：仅在用户主动点击分享时将当前视图数据与进度保存到分享服务，支持设置 1 小时 / 3 天 / 7 天 / 30 天有效期与访问密码。
- **失败排查**：按页面声明，仅在单文件解析失败且符合大小限制时提交排查元数据与临时样本，样本仅管理员可下载并在到期后自动清理；详细说明见 [`online/PRIVACY.md`](online/PRIVACY.md) 与 [`online/FAILURE-RECORDS.md`](online/FAILURE-RECORDS.md)。
- **自部署提示**：聊天室、统计、失败排查和邮件反馈均有独立开关与配置，自部署时请根据实际启用的服务调整页面说明。

</details>

<details>
<summary><strong>更新记录与开源来源</strong></summary>

- 最新改动见 [`CHANGELOG.md`](CHANGELOG.md)；在线版最初公开基线记录见 [`online/SOURCE-PROVENANCE.json`](online/SOURCE-PROVENANCE.json)。
- 微信小程序与鸿蒙应用不在本仓库开源范围内。

</details>

---

## 🙏 致谢与许可

衷心感谢 [InteractiveHtmlBom](https://github.com/openscopeproject/InteractiveHtmlBom)、[InteractiveHtmlBomForAD](https://github.com/lianlian33/InteractiveHtmlBomForAD) 以及所有相关开源项目。

本仓库新增原创代码采用 [MIT License](LICENSE) 开源；第三方代码、字体和数据沿用其原有许可，详见 [docs/THIRD-PARTY.md](docs/THIRD-PARTY.md) 与 [`online/THIRD-PARTY-NOTICES.txt`](online/THIRD-PARTY-NOTICES.txt)。

<div align="center">
  <sub>如果这个工具帮你省下了找焊盘的时间，欢迎点一颗 ⭐ Star 支持！</sub>
</div>
