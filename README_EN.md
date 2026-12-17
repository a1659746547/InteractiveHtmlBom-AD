<div align="center">

<a href="https://pcb.kn21.xyz/">
  <img src="online/favicon.svg" alt="PCB Soldering Assistant Logo" width="72" height="72" />
</a>

# PCB Soldering Assistant · InteractiveHtmlBom-AD

**Drop a PCB or Gerber file to open an interactive BOM and 2D assembly viewer right in your browser.**

Locate components · Track soldering progress · Export standalone HTML / Excel · Inspect Gerber layers

<p>
  <a href="https://pcb.kn21.xyz/">
    <img src="https://img.shields.io/badge/Live_Demo-pcb.kn21.xyz-2563eb?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Live Demo" />
  </a>
  <a href="https://github.com/a1659746547/InteractiveHtmlBom-AD/stargazers">
    <img src="https://img.shields.io/github/stars/a1659746547/InteractiveHtmlBom-AD?style=for-the-badge&color=0ea5e9&label=Stars" alt="GitHub Stars" />
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/License-MIT-10b981?style=for-the-badge" alt="MIT License" />
  </a>
  <img src="https://img.shields.io/badge/Python-3.10%2B_Zero_npm-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.10+" />
</p>

<p>
  <a href="README.md">简体中文</a> ·
  <strong>English</strong> ·
  <a href="https://pcb.kn21.xyz/">Live App</a> ·
  <a href="#-local-preview--development">Local Setup</a> ·
  <a href="online/DEPLOYMENT.md">Deployment</a> ·
  <a href="docs/altium-exporter.md">AD Script</a> ·
  <a href="https://github.com/a1659746547/InteractiveHtmlBom-AD/issues">Issues</a>
</p>

</div>

---

## ✨ Preview

> Side-by-side interactive BOM and front/back PCB layout with live soldering progress tracking across desktop, tablet, and mobile.

<p align="center">
  <img src="docs/assets/viewer-demo.png" alt="Interactive BOM and PCB Assembly Viewer" width="100%" />
</p>

<details>
<summary><strong>View Homepage (Light / Soft / Blue / Green / Dark themes — adapts automatically to your GitHub theme)</strong></summary>
<br />
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/home-dark.png" />
    <source media="(prefers-color-scheme: light)" srcset="docs/assets/home-light.png" />
    <img src="docs/assets/home-light.png" alt="PCB Soldering Assistant Homepage" width="100%" />
  </picture>
</p>
</details>

---

## 🎯 Highlights

<table>
  <tr>
    <td width="33%" valign="top">
      <h3>⚡ Zero-Install Local Parsing</h3>
      <p>Open native PCB and Gerber files directly in the browser without launching heavyweight EDA suites. Standard parsing stays in local browser memory.</p>
    </td>
    <td width="33%" valign="top">
      <h3>🎯 Built for Hand Soldering</h3>
      <p>Sticky search/filter bar &amp; table headers, grouped/detail BOM toggle, Front/Back/Both canvas sync, progress checkboxes, and Next/Previous unfinished jumping.</p>
    </td>
    <td width="33%" valign="top">
      <h3>📦 Export &amp; Self-Hosting</h3>
      <p>Export Excel / CSV BOMs or progress-embedded offline HTML. Optional zero-dependency Python backend adds password-protected share links, chat, feedback, and an admin console.</p>
    </td>
  </tr>
</table>

- **ZIP & Multi-Board Projects**: Drop `.zip` archives or multi-board EasyEDA Pro projects and select the target PCB interactively.
- **Gerber Production Viewer**: Layer visibility toggles, overlay stacking, active-layer bring-to-front, distance measurement, and same-layer copper connectivity highlighting.
- **Multi-Theme & Multilingual UI**: 5 themes with flash-free dark mode boot, custom accent colors, and 10 UI languages.
- **Original Altium Designer Script Preserved**: Evolved from the AD exporter script; [`InteractiveHtmlBom.PrjScr`](InteractiveHtmlBom.PrjScr) and [its documentation](docs/altium-exporter.md) remain intact.

---

## 📂 Supported Formats

| EDA / Format | Extensions | Capabilities & Boundaries |
| :--- | :--- | :--- |
| **Altium Designer** | `.PcbDoc` | Interactive BOM & 2D assembly view (tolerates non-copper/mask pads, legacy text, and large-radius arc outlines) |
| **KiCad** | `.kicad_pcb` | Interactive BOM & 2D assembly view |
| **EasyEDA Pro** | `.eprj2` / `.epro` / `.epro2` | Full V2 / V3 project support with PCB picker |
| **EasyEDA Standard** | `.json` | PCB source JSON (not schematic JSON) |
| **PADS Layout ASCII** | `.asc` | ASCII assembly preview (export binary `.pcb` to ASCII in PADS first) |
| **Gerber / Excellon** | `.gbr` / `.gtl` / `.gbl` / `.drl`, etc. | Production layer viewer, measurement, same-layer highlight (no BOM) |
| **Standard ZIP** | `.zip` | Reads supported PCB or Gerber files inside (encrypted ZIP / RAR / 7z unsupported) |

> [!NOTE]
> Intended for hand-soldering and assembly reference. 3D bodies, inner copper planes, and certain custom copper fills have rendering limitations—always verify critical manufacturing details in your native EDA tool.

---

## 🏗 Architecture

```mermaid
flowchart LR
    U["PCB / Gerber / ZIP"] --> B["In-Browser Web Worker Parser\n(Local Memory · No Upload)"]
    B --> V1["Interactive BOM + 2D Board\n(Sticky Search · Progress · HTML/CSV Export)"]
    B --> V2["Gerber Workspace\n(Layers · Measure · Same-Layer Highlight)"]
    V1 -. "Optional: Share Links" .-> S1["share_server.py\n(Expiry + Password)"]
    V1 -. "Optional: Feedback / Chat" .-> S2["feedback_server.py\nchat_server.py"]
    V1 -. "Optional: Analytics & Diagnostics" .-> S3["analytics_server.py\n(/stats/ Web Admin Console)"]
```

---

## 🚀 Local Preview & Development

Requires **Python 3.10+** only — **no `npm` or bundler toolchain needed**:

```sh
git clone https://github.com/a1659746547/InteractiveHtmlBom-AD.git
cd InteractiveHtmlBom-AD
python online/start_local.py
```

Open `http://127.0.0.1:8883/`. Local preview data is isolated inside `online/.local-data/`.

### Build & Test

Pre-built HTML pages are committed for instant use. After editing files under `online/src/`:

```sh
python online/build.py                                       # Rebuild online/index.html & online/gerber.html
python online/build.py --check                               # Verify build outputs match sources
python -m unittest discover -s online/tests -p "test_*.py"   # Run isolated regression test suite
```

For production Nginx + systemd deployment, see [`online/DEPLOYMENT.md`](online/DEPLOYMENT.md). Never expose the entire repository directory as a public web root.

---

## 🙏 Credits & License

Built with gratitude to [InteractiveHtmlBom](https://github.com/openscopeproject/InteractiveHtmlBom), [InteractiveHtmlBomForAD](https://github.com/lianlian33/InteractiveHtmlBomForAD), and their open-source dependencies.

Original code in this repository is licensed under the [MIT License](LICENSE). Third-party components retain their original licenses—see [docs/THIRD-PARTY.md](docs/THIRD-PARTY.md) and [`online/THIRD-PARTY-NOTICES.txt`](online/THIRD-PARTY-NOTICES.txt).
