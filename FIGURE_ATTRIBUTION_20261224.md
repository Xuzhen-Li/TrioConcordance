# Figure attribution (2026-12-24)

New teaching figures for this repository. All five are **schematics / teaching diagrams** drawn by the Python scripts in `figures/verified_20261224/scripts/`. They are not experimental data and use no external images.

Guides: [English](figures/verified_20261224/README.md) | [中文](figures/verified_20261224/README.zh.md)

| Figure | Size (px) | Licence | Source / generating script | SHA-256 |
| --- | --- | --- | --- | --- |
| [fig01_overview_three_datasets.png](figures/verified_20261224/fig01_overview_three_datasets.png)<br>Three input matrices, the call-by-call comparison, and the two modules | 2000 x 1180, 300 DPI PNG | CC0 1.0 | [scripts/generate_figures.py](figures/verified_20261224/scripts/generate_figures.py) with [scripts/draw_helpers.py](figures/verified_20261224/scripts/draw_helpers.py) | `e8a2ed42b6d590fc6e9eb9d9272d36d98d83ab745564f20eb75e74959dc246dc` |
| [fig02_input_and_standardisation.png](figures/verified_20261224/fig02_input_and_standardisation.png)<br>Input column layout, sample renaming, and genotype standardisation rules | 2000 x 1180, 300 DPI PNG | CC0 1.0 | [scripts/generate_figures.py](figures/verified_20261224/scripts/generate_figures.py) with [scripts/draw_helpers.py](figures/verified_20261224/scripts/draw_helpers.py) | `157b9d7ab3bd07dbdfc028049e8914fc189026315497c889b5be67333449b2c5` |
| [fig03_ten_way_states.png](figures/verified_20261224/fig03_ten_way_states.png)<br>The 10 mutually exclusive states (A/B split by missing WGS call) | 2000 x 1240, 300 DPI PNG | CC0 1.0 | [scripts/generate_figures.py](figures/verified_20261224/scripts/generate_figures.py) with [scripts/draw_helpers.py](figures/verified_20261224/scripts/draw_helpers.py) | `082c838883622cdcbef4e39db40d00e7f0edbcb0a3c0caee29543f2697a4100b` |
| [fig04_capture_error_transitions.png](figures/verified_20261224/fig04_capture_error_transitions.png)<br>Capture-error selection rule and transition labels (toy values) | 2000 x 1120, 300 DPI PNG | CC0 1.0 | [scripts/generate_figures.py](figures/verified_20261224/scripts/generate_figures.py) with [scripts/draw_helpers.py](figures/verified_20261224/scripts/draw_helpers.py) | `c15f89f5e1e56865c155f54fa6d5fe2c360de4278c9911b576dca8af02232326` |
| [fig05_pipeline_and_outputs.png](figures/verified_20261224/fig05_pipeline_and_outputs.png)<br>From VCF files to the four output files | 2000 x 1200, 300 DPI PNG | CC0 1.0 | [scripts/generate_figures.py](figures/verified_20261224/scripts/generate_figures.py) with [scripts/draw_helpers.py](figures/verified_20261224/scripts/draw_helpers.py) | `d5b92c66933cff4999a4632549587ebcfba265c1ff820fbcc4bc303cb339b378` |

## Licence

The figures and the two drawing scripts in `figures/verified_20261224/` are released under [CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). Repository licence: none declared in the repository. No third-party images are included. Fonts used at render time (Noto Sans CJK, DejaVu Sans Mono) are not redistributed.

## Reproduce

```bash
cd figures/verified_20261224
python3 scripts/generate_figures.py
sha256sum *.png
```

Needs Python 3 and Pillow. The script refuses to overwrite existing files; pass another output folder as the first argument to render elsewhere, then compare checksums.

## 中文说明

本仓库新增的 5 张图都是教学示意图，由 `figures/verified_20261224/scripts/` 中的 Python 脚本绘制，不是实验数据，也没有使用外部图片。图和绘图脚本以 CC0 1.0 发布。上表列出每张图的尺寸、许可、生成脚本和 SHA-256。
