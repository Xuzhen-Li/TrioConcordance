# TrioConcordance: illustrated beginner's guide

[中文](README.zh.md)

All figures in this folder are **schematics / teaching diagrams** drawn by the Python scripts in [`scripts/`](scripts/). They use toy example values only and are **not experimental data**.

## 1. What is this tool?

TrioConcordance is a Python script, [`TrioConcordance.py`](../../TrioConcordance.py), that compares **three genotype datasets** for the same loci and the same samples. The repository gives whole-genome sequencing (WGS), target capture and a reference panel as examples.

Despite the name, the "trio" here is **three datasets**, not a father-mother-child family. The script does not check Mendelian inheritance.

Terms used below:

- **Locus** (plural loci): one position in the genome.
- **Genotype**: the pair of alleles a sample carries at a locus, for example `0/0`, `0/1` or `1/1`.
- **Concordance**: whether two or three calls at the same locus and sample agree.
- **IBS** (identical by state): comparing the allele states as written, without asking whether they were inherited from the same ancestor.

## 2. Why is it useful?

When the same samples are genotyped in more than one way, the calls can disagree. TrioConcordance counts, for every locus and sample, which of the three datasets agree. It then lists the cases where WGS and the reference agree but capture does not, and draws a stacked bar chart of the results.

![Overview](fig01_overview_three_datasets.png)

**Figure 1.** Three input matrices go into one call-by-call comparison, which feeds two modules: the 10-way state classification and the capture-error transition profiling.

## 3. Input layout and genotype standardisation

Each matrix is tab-separated and has no header row. Columns 1-4 are CHROM, POS, REF and ALT; the script keeps CHROM and POS and does not use REF and ALT. Column 5 onward holds one genotype per sample.

![Input and standardisation](fig02_input_and_standardisation.png)

**Figure 2.** Column layout and the rules in `standardize_genotype()`:

1. An empty value, `.`, or a value starting with `./.` becomes missing (`./.`).
2. Text before the last `=` is dropped, so `S1=0/1` becomes `0/1`.
3. `|` is replaced by `/`, so phased calls are treated as unphased.
4. A call with fewer than two alleles, or with non-numeric alleles, becomes `./.`.
5. Each allele greater than 0 becomes 1, and the two alleles are sorted. So `1/0` becomes `0/1`, and a multi-allelic call such as `1/2` is read as `1/1`.

The result is one of four values: `0/0`, `0/1`, `1/1`, `./.`.

Samples are renamed by column position to `Sample_1`, `Sample_2`, and so on. Keep the samples in the same column order in all three files.

## 4. The 10 states

![Ten states](fig03_ten_way_states.png)

**Figure 3.** Every locus x sample is first split by the WGS call: **A** if WGS is missing, **B** if WGS is present. It is then placed in one of five agreement patterns:

| Pattern | Meaning |
| --- | --- |
| 1 All_Eq | all three calls agree |
| 2 WC_Only | WGS = Capture, both differ from Reference |
| 3 WR_Only | WGS = Reference, both differ from Capture |
| 4 CR_Only | Capture = Reference, both differ from WGS |
| 5 All_Diff | all three calls differ |

This gives the 10 category names written to the output tables, from `A1_Miss_All_Eq` to `B5_Pres_All_Diff`.

## 5. Capture-error transitions

![Capture-error transitions](fig04_capture_error_transitions.png)

**Figure 4.** Module 2 keeps only cells where `WGS == Reference` and `WGS != Capture`. For each such cell it records a transition written as `WGS->Capture`, and counts them per sample. The values in the figure are toy examples.

## 6. Running it and reading the output

![Pipeline and outputs](fig05_pipeline_and_outputs.png)

**Figure 5.** Prepare the matrices with `bcftools query`, run the script, and collect four files:

| File | Content |
| --- | --- |
| `[prefix]_Global_Stats.tsv` | `Category`, `Count` over all samples and loci |
| `[prefix]_Sample_Stats.tsv` | `Sample` plus one column for each of the 10 states |
| `[prefix]_Capture_Error_Transitions.tsv` | `Sample`, `Transition`, `Count` |
| `[prefix]_Concordance_Distribution.pdf` | stacked bars of the share of loci in each state, per sample |

```bash
python TrioConcordance.py -w wgs_matrix.txt -c cap_matrix.txt -r ref_matrix.txt -o ./Results -p MyAnalysis
```

Before trusting the output:

- All three matrices must have the same shape. Otherwise the script stops with `Matrix dimension mismatch`.
- The repository defines no pass/fail thresholds. Read the category shares as a description of agreement.
- Requirements: Python 3.6+, pandas, matplotlib.

## 7. Reproducing the figures

```bash
cd figures/verified_20261224
python3 scripts/generate_figures.py            # needs Python 3 and Pillow; uses Noto Sans CJK and DejaVu Sans Mono
```

The script writes the five PNG files into `figures/verified_20261224/` and refuses to overwrite existing files. If the files already exist, give another output folder as the first argument. Licences and SHA-256 checksums are listed in [`FIGURE_ATTRIBUTION_20261224.md`](../../FIGURE_ATTRIBUTION_20261224.md).
