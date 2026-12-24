# TrioConcordance：零基础图解指南

[English](README.md)

本文件夹中的所有图都是**教学示意图**，由 [`scripts/`](scripts/) 里的 Python 脚本绘制。图中只用了示例数值，**不是实验数据**。

## 1. 这个工具是什么？

TrioConcordance 是一个 Python 脚本 [`TrioConcordance.py`](../../TrioConcordance.py)。它比较**三个基因型数据集**，前提是三个数据集有相同的位点、相同的样本。仓库举的例子是全基因组测序（WGS）、目标区域捕获和参考面板。

虽然名字里有 Trio，但这里的“三”指**三个数据集**，不是父-母-子家系。脚本不做孟德尔遗传检验。

下文会用到的术语：

- **位点**（locus，复数 loci）：基因组上的一个位置。
- **基因型**（genotype）：一个样本在某个位点上的两个等位基因，例如 `0/0`、`0/1`、`1/1`。
- **一致性**（concordance）：同一位点、同一样本上的两个或三个基因型是否相同。
- **IBS**（identical by state，状态一致）：只比较写出来的等位基因是否相同，不追问它们是否来自同一个祖先。

## 2. 为什么需要它？

同一样本用不同方法做基因型分型时，结果可能不一致。TrioConcordance 对每个位点、每个样本，统计三个数据集中哪些彼此一致。接着，它列出“WGS 与参考一致、但捕获不一致”的情况，并画出结果的堆叠柱状图。

![总览](fig01_overview_three_datasets.png)

**图 1.** 三个输入矩阵进入逐个比较，然后分成两个模块：10 类状态分类，以及捕获错误转换统计。

## 3. 输入格式与基因型标准化

每个矩阵用制表符分隔，没有表头行。第 1–4 列是 CHROM、POS、REF、ALT；脚本保留 CHROM 和 POS，不用 REF 和 ALT。第 5 列起每列是一个样本的基因型。

![输入与标准化](fig02_input_and_standardisation.png)

**图 2.** 列的布局，以及 `standardize_genotype()` 的规则：

1. 空值、`.`，或以 `./.` 开头的值，都记为缺失（`./.`）。
2. 去掉最后一个 `=` 之前的文字，所以 `S1=0/1` 变成 `0/1`。
3. 把 `|` 换成 `/`，所以定相的基因型按未定相处理。
4. 等位基因不足两个，或等位基因不是数字，记为 `./.`。
5. 大于 0 的等位基因都改成 1，然后把两个等位基因排序。所以 `1/0` 变成 `0/1`；像 `1/2` 这样的多等位基因结果会被读成 `1/1`。

最后只剩四种值：`0/0`、`0/1`、`1/1`、`./.`。

样本按列的位置重新命名为 `Sample_1`、`Sample_2` 等。三个文件里样本的列顺序必须一致。

## 4. 10 种状态

![10 种状态](fig03_ten_way_states.png)

**图 3.** 每个“位点 × 样本”先按 WGS 的结果分开：WGS 缺失记为 **A**，WGS 有结果记为 **B**。然后再归入五种一致模式之一：

| 模式 | 含义 |
| --- | --- |
| 1 All_Eq | 三者全部一致 |
| 2 WC_Only | WGS = 捕获，两者都与参考不同 |
| 3 WR_Only | WGS = 参考，两者都与捕获不同 |
| 4 CR_Only | 捕获 = 参考，两者都与 WGS 不同 |
| 5 All_Diff | 三者互不相同 |

这样得到输出表中的 10 个类别名，从 `A1_Miss_All_Eq` 到 `B5_Pres_All_Diff`。

## 5. 捕获错误转换

![捕获错误转换](fig04_capture_error_transitions.png)

**图 4.** 模块 2 只保留满足 `WGS == Reference` 且 `WGS != Capture` 的格子。对每个这样的格子，记录一条写成 `WGS->Capture` 的转换，并按样本计数。图中的数值是示例。

## 6. 运行与读懂输出

![流程与输出](fig05_pipeline_and_outputs.png)

**图 5.** 先用 `bcftools query` 准备矩阵，再运行脚本，最后得到四个文件：

| 文件 | 内容 |
| --- | --- |
| `[prefix]_Global_Stats.tsv` | `Category`、`Count`，汇总所有样本和位点 |
| `[prefix]_Sample_Stats.tsv` | `Sample`，加上 10 种状态各一列 |
| `[prefix]_Capture_Error_Transitions.tsv` | `Sample`、`Transition`、`Count` |
| `[prefix]_Concordance_Distribution.pdf` | 堆叠柱状图：每个样本中各状态位点所占比例 |

```bash
python TrioConcordance.py -w wgs_matrix.txt -c cap_matrix.txt -r ref_matrix.txt -o ./Results -p MyAnalysis
```

相信输出之前，先检查：

- 三个矩阵的形状必须相同，否则脚本会报 `Matrix dimension mismatch` 并停止。
- 仓库没有定义合格/不合格的阈值。各类别的比例只能当作对一致性的描述。
- 依赖：Python 3.6+、pandas、matplotlib。

## 7. 复现这些图

```bash
cd figures/verified_20261224
python3 scripts/generate_figures.py            # 需要 Python 3 和 Pillow；字体用 Noto Sans CJK 和 DejaVu Sans Mono
```

脚本把 5 张 PNG 写入 `figures/verified_20261224/`，不会覆盖已有文件。如果文件已存在，可以把另一个输出文件夹作为第一个参数传入。许可和 SHA-256 校验值见 [`FIGURE_ATTRIBUTION_20261224.md`](../../FIGURE_ATTRIBUTION_20261224.md)。
