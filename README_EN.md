<div align="center">

<a href="https://pcb.kn21.xyz/">
  <img src="online/favicon.svg" alt="PCB Soldering Assistant" width="56" height="56" />
</a>

# PCB Soldering Assistant · InteractiveHtmlBom-AD

Open PCB or Gerber files directly in the browser to inspect interactive BOMs, locate parts, and track hand-soldering progress.

<p>
  <a href="https://pcb.kn21.xyz/"><img src="https://img.shields.io/badge/Live-pcb.kn21.xyz-2563eb?style=flat-square" alt="Live Site" /></a>
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776ab?style=flat-square" alt="Python 3.10+" />
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-10b981?style=flat-square" alt="MIT License" /></a>
</p>

<p>
  <a href="README.md">简体中文</a> ·
  <strong>English</strong> ·
  <a href="https://pcb.kn21.xyz/">Live Site</a> ·
  <a href="#local-preview">Local Preview</a> ·
  <a href="online/DEPLOYMENT.md">Deployment</a> ·
  <a href="docs/altium-exporter.md">AD Script</a> ·
  <a href="CHANGELOG.md">Changelog</a>
</p>

</div>

<p align="center">
  <img src="docs/assets/viewer-demo.png" alt="Interactive BOM and dual-side PCB assembly view" width="100%" />
</p>

<details>
<summary>Homepage preview (Light / Dark themes)</summary>
<br />
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/home-dark.png" />
  <source media="(prefers-color-scheme: light)" srcset="docs/assets/home-light.png" />
  <img src="docs/assets/home-light.png" alt="PCB Soldering Assistant Homepage" width="100%" />
</picture>
</details>

---

Started as an Altium Designer script exporter; the repository now includes both the browser-based online version and the original AD script.

## Usage Options

| Mode | Best For | Entry |
| --- | --- | --- |
| **Online** | Open PCB or Gerber files directly without installing EDA tools | [pcb.kn21.xyz](https://pcb.kn21.xyz/) |
| **Local / Self-hosted** | Offline preview or running on your own server | [`online/`](online/) · [Deployment](online/DEPLOYMENT.md) |
| **AD Script** | Export standalone HTML BOM directly inside Altium Designer | [`InteractiveHtmlBom.PrjScr`](InteractiveHtmlBom.PrjScr) · [Guide](docs/altium-exporter.md) |

## Features

- **Interactive BOM & Board Sync**: Reference lookup, filtering, grouped/detail toggle, Front/Back/Both views, and sticky search bar & table headers while scrolling.
- **Soldering Progress**: Check off placed parts, jump to previous/next unfinished component, and export Excel / CSV BOMs or standalone HTML with saved progress.
- **ZIP & Multi-Board Projects**: Open `.zip` archives directly and pick the target PCB in multi-board projects.
- **Gerber Workspace**: Layer visibility, stacking, bring-active-layer-to-top, measurement, and same-layer copper connectivity highlight.
- **Responsive & Themed**: Desktop, tablet, and mobile layouts with 5 themes, dark mode, and 10 languages.
- **Optional Backend**: Expiring & password-protected share links, email feedback, public chat room, usage stats, and `/stats/` admin panel.

## Supported Formats

| Software / Format | Files | Scope & Limits |
| --- | --- | --- |
| **Altium Designer** | `.PcbDoc` | Interactive BOM & 2D assembly view |
| **KiCad** | `.kicad_pcb` | Interactive BOM & 2D assembly view |
| **EasyEDA Pro** | `.eprj2` / `.epro` / `.epro2` | V2 / V3 project archives with board selector |
| **EasyEDA Standard** | `.json` | PCB source JSON (not schematic JSON) |
| **PADS Layout ASCII** | `.asc` | ASCII assembly preview (binary `.pcb` unsupported) |
| **Gerber / Excellon** | `.gbr` / `.gtl` / `.gbl` / `.drl`, etc. | Production layer viewer, no BOM |
| **Standard ZIP** | `.zip` | Reads supported formats inside; no encrypted ZIP / RAR / 7z |

> [!NOTE]
> Intended for soldering and assembly reference. 3D bodies, inner copper planes, and certain fills are not rendered; always verify against the original EDA design.

## Local Preview

Requires Python 3.10+, no `npm`:

```sh
git clone https://github.com/a1659746547/InteractiveHtmlBom-AD.git
cd InteractiveHtmlBom-AD
python online/start_local.py
```

Open `http://127.0.0.1:8883/`. Local runtime data stays in `online/.local-data/`.

Rebuild and test after modifying `online/src/`:

```sh
python online/build.py
python online/build.py --check
python -m unittest discover -s online/tests -p "test_*.py"
```

See [`online/DEPLOYMENT.md`](online/DEPLOYMENT.md) for server setup. Do not expose the entire repository as a public web root.

## Credits & License

Thanks to [InteractiveHtmlBom](https://github.com/openscopeproject/InteractiveHtmlBom), [InteractiveHtmlBomForAD](https://github.com/lianlian33/InteractiveHtmlBomForAD), and their dependencies.

Original code is under the [MIT License](LICENSE). Third-party components keep their original licenses—see [docs/THIRD-PARTY.md](docs/THIRD-PARTY.md) and [`online/THIRD-PARTY-NOTICES.txt`](online/THIRD-PARTY-NOTICES.txt).
