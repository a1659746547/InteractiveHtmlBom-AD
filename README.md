<div align="center">

<a href="https://pcb.kn21.xyz/">
  <img src="online/favicon.svg" alt="PCB 焊接助手" width="56" height="56" />
</a>

# PCB 焊接助手 · InteractiveHtmlBom-AD

浏览器直接打开 PCB 或 Gerber 文件，查看交互式 BOM、定位元件并记录焊接进度。

<p>
  <a href="https://pcb.kn21.xyz/"><img src="https://img.shields.io/badge/在线体验-pcb.kn21.xyz-2563eb?style=flat-square" alt="在线体验" /></a>
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776ab?style=flat-square" alt="Python 3.10+" />
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-10b981?style=flat-square" alt="MIT License" /></a>
</p>

<p>
  <strong>简体中文</strong> ·
  <a href="README_EN.md">English</a> ·
  <a href="https://pcb.kn21.xyz/">在线使用</a> ·
  <a href="#本地预览">本地运行</a> ·
  <a href="online/DEPLOYMENT.md">部署说明</a> ·
  <a href="docs/altium-exporter.md">AD 脚本</a> ·
  <a href="CHANGELOG.md">更新记录</a>
</p>

</div>

<p align="center">
  <img src="docs/assets/viewer-demo.png" alt="交互式 BOM 与双面装配视图" width="100%" />
</p>

<details>
<summary>查看首页界面（支持浅色 / 夜间等多种主题）</summary>
<br />
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/home-dark.png" />
  <source media="(prefers-color-scheme: light)" srcset="docs/assets/home-light.png" />
  <img src="docs/assets/home-light.png" alt="PCB 焊接助手首页" width="100%" />
</picture>
</details>

---

本项目从 Altium Designer 导出脚本发展而来，仓库同时保留当前在线版源码与原有 AD 脚本工具。

## 使用方式

| 方式 | 适用场景 | 入口 |
| --- | --- | --- |
| **在线版** | 直接在浏览器打开 PCB 或 Gerber，无需安装 EDA 软件 | [pcb.kn21.xyz](https://pcb.kn21.xyz/) |
| **本地 / 自部署** | 本机离线预览，或部署到自己的服务器 | [`online/`](online/) · [部署说明](online/DEPLOYMENT.md) |
| **AD 脚本** | 在 Altium Designer 内部直接导出独立 HTML BOM | [`InteractiveHtmlBom.PrjScr`](InteractiveHtmlBom.PrjScr) · [使用说明](docs/altium-exporter.md) |

## 功能说明

- **交互式 BOM 与板图联动**：位号查找、筛选、分组/明细切换、正面/背面/双面视图，滚动时搜索栏与表头保持置顶。
- **焊接进度记录**：勾选装配状态，支持跳转上一个 / 下一个未完成元件，导出 Excel / CSV BOM 或携带当前进度的离线 HTML。
- **压缩包与多板工程**：支持普通 `.zip` 直接读取，多板工程可弹窗选择目标 PCB。
- **Gerber 图层查看**：图层显隐、叠加、选中层置顶、测距及同层图形连通高亮。
- **多端与外观**：适配桌面、平板和手机，支持 5 套主题、夜间模式与多语言。
- **可选后端服务**：提供带有效期与访问密码的直链分享、邮件反馈、公共聊天室、使用统计及 `/stats/` 管理后台。

## 支持格式

| 软件 / 格式 | 文件 | 说明与边界 |
| --- | --- | --- |
| **Altium Designer** | `.PcbDoc` | BOM 与二维装配查看 |
| **KiCad** | `.kicad_pcb` | BOM 与二维装配查看 |
| **立创 EDA 专业版** | `.eprj2` / `.epro` / `.epro2` | V2 / V3 完整工程，支持选择 PCB |
| **立创 EDA 标准版** | `.json` | PCB 源工程，非原理图 JSON |
| **PADS Layout ASCII** | `.asc` | ASCII 装配预览，二进制 `.pcb` 暂不支持 |
| **Gerber / Excellon** | `.gbr` / `.gtl` / `.gbl` / `.drl` 等 | 生产图层查看，不含 BOM 与元件型号 |
| **普通 ZIP** | `.zip` | 读取包内受支持格式，不支持加密 ZIP、RAR、7z |

> [!NOTE]
> 用于手工焊接与装配核对。3D、部分铜皮、内层铜及特殊焊盘存在展示限制，请以原始 EDA 工程为准；Gerber 同层连通高亮不等同于跨层电气网络。

## 本地预览

需要 Python 3.10+，无需 `npm`：

```sh
git clone https://github.com/a1659746547/InteractiveHtmlBom-AD.git
cd InteractiveHtmlBom-AD
python online/start_local.py
```

浏览器打开 `http://127.0.0.1:8883/`。本地数据保存在 `online/.local-data/`，不连接生产服务。

页面已预先构建，修改 `online/src/` 后重新构建与测试：

```sh
python online/build.py
python online/build.py --check
python -m unittest discover -s online/tests -p "test_*.py"
```

服务器部署见 [`online/DEPLOYMENT.md`](online/DEPLOYMENT.md)。不要把整个仓库直接作为公开网站根目录。

## 数据与隐私

常规解析在浏览器本地内存完成，解析成功的文件不会上传。主动生成分享链接时会将视图数据与进度保存到分享服务；失败排查在符合规则时会提交元数据与限时样本，详见 [`online/PRIVACY.md`](online/PRIVACY.md) 与 [`online/FAILURE-RECORDS.md`](online/FAILURE-RECORDS.md)。

<details>
<summary>目录结构</summary>

```text
online/                    在线版源码：网页、可选后端、配置模板与测试
  src/index/               PCB 解析、导入、主题、分享、反馈、聊天、统计等脚本
  src/gerber/              Gerber 解析、图层工作区与测量脚本
  src/*.template.html      页面结构与样式模板
  analytics/               管理后台、访问统计与失败排查
  tests/                   使用临时目录与合成数据的隔离测试
  build.py                 页面构建与校验脚本
docs/                      AD 脚本说明、截图资源与第三方许可说明
core/ ecad/ dist/ web/     原有 AD 脚本与导出查看器资源
Initialize.bat             原 AD 脚本初始化入口
InteractiveHtmlBom.PrjScr  原 AD 脚本工程
```

</details>

## 参考与许可

参考并感谢 [InteractiveHtmlBom](https://github.com/openscopeproject/InteractiveHtmlBom)、[InteractiveHtmlBomForAD](https://github.com/lianlian33/InteractiveHtmlBomForAD) 及相关开源依赖。

本仓库新增原创代码采用 [MIT License](LICENSE)；第三方代码、字体和数据沿用各自原许可，见 [docs/THIRD-PARTY.md](docs/THIRD-PARTY.md) 和 [`online/THIRD-PARTY-NOTICES.txt`](online/THIRD-PARTY-NOTICES.txt)。微信小程序和鸿蒙应用不在本仓库开源范围内。
