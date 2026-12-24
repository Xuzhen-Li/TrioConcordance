#!/usr/bin/env python3
"""Generate the TrioConcordance teaching schematics (schematic only; no real data).

Writes PNG files next to this script's parent folder. Existing files are never overwritten.
Usage: python3 generate_figures.py [output_dir]
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from draw_helpers import Canvas, PAL, INK, MUTED, font  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(HERE)
TAG = "Schematic / 教学示意图 - drawn from the repository code, not experimental data"
MONO_OK = True


def out(name):
    return os.path.join(OUT, name)


def cell_grid(c, x, y, rows, cols, cw, ch, fills=None, labels=None, size=22, mono=True):
    for r in range(rows):
        for k in range(cols):
            f = "#FFFFFF"
            if fills and (r, k) in fills:
                f = fills[(r, k)]
            c.d.rectangle((x + k * cw, y + r * ch, x + (k + 1) * cw, y + (r + 1) * ch),
                          fill=f, outline="#9AA5B1", width=2)
            if labels and (r, k) in labels:
                c.text(x + k * cw + cw / 2, y + r * ch + ch / 2, labels[(r, k)], size, False, INK,
                       mono=mono, anchor="mm")


# ---------------------------------------------------------------- fig 1
def fig1():
    c = Canvas(2000, 1180, "TrioConcordance: comparing three genotype datasets",
               "One locus, one sample, three calls: WGS, target capture and a reference panel", TAG)
    names = [("WGS matrix  (-w)", "blue", "wgs_matrix.txt"),
             ("Capture matrix  (-c)", "orange", "cap_matrix.txt"),
             ("Reference matrix  (-r / --crr)", "teal", "ref_matrix.txt")]
    xs = [90, 720, 1350]
    for (t, col, fn), x in zip(names, xs):
        c.card(x, 190, 560, 470, t, None, col, tsize=30)
        c.text(x + 280, 252, fn, 24, False, MUTED, mono=True, anchor="ma")
        labels = {}
        head = ["CHROM", "POS", "REF", "ALT", "S1=GT", "S2=GT"]
        for k, h in enumerate(head):
            labels[(0, k)] = h
        body = [["chr1", "1012", "A", "G", "0/0", "0/1"],
                ["chr1", "2340", "C", "T", "0/1", "1/1"],
                ["chr2", "880", "G", "A", "./.", "0/0"],
                ["chr2", "1590", "T", "C", "1/1", "0/1"]]
        for r, row in enumerate(body):
            for k, v in enumerate(row):
                labels[(r + 1, k)] = v
        fills = {(r, k): "#F3F4F6" for r in range(5) for k in range(4)}
        fills.update({(0, k): "#E4E7EB" for k in range(6)})
        fills[(1, 4)] = PAL[col][0]
        fills[(1, 5)] = PAL[col][0]
        cell_grid(c, x + 28, 300, 5, 6, 84, 60, fills, labels, size=20)
        c.text(x + 280, 615, "tab-separated, no header row", 21, False, MUTED, anchor="ma")
    c.text(1000, 745, "All three matrices must have the same loci and the same samples, in the same order (same shape).",
           26, True, INK, anchor="ma")
    for x in xs:
        c.arrow((x + 280, 665), (1000 + (x - 720) * 0.25, 715))
    c.card(560, 795, 880, 150, "Compare call by call", "For every locus and every sample, compare the three standardised genotypes", "purple", tsize=30, bsize=25)
    c.arrow((820, 945), (640, 990))
    c.arrow((1180, 945), (1360, 990))
    c.card(150, 995, 800, 110, "Module 1: 10-way state classification", None, "green", tsize=28)
    c.card(1050, 995, 800, 110, "Module 2: capture-error transitions", None, "green", tsize=28)
    c.save(out("fig01_overview_three_datasets.png"))


# ---------------------------------------------------------------- fig 2
def fig2():
    c = Canvas(2000, 1180, "Input layout and genotype standardisation",
               "How TrioConcordance.py reads each matrix and rewrites each genotype call", TAG)
    c.text(90, 180, "1  Column layout (read with header=None)", 30, True, INK)
    labels = {}
    head = ["CHROM", "POS", "REF", "ALT", "S1=GT", "S2=GT", "S3=GT"]
    for k, h in enumerate(head):
        labels[(0, k)] = h
    rows = [["chr1", "1012", "A", "G", "0/0", "0|1", "1/1"],
            ["chr1", "2340", "C", "T", "1/0", "./.", "0/2"],
            ["chr2", "880", "G", "A", ".", "0/1", "2/2"]]
    for r, row in enumerate(rows):
        for k, v in enumerate(row):
            labels[(r + 1, k)] = v
    fills = {}
    for r in range(4):
        for k in range(7):
            fills[(r, k)] = "#E3F0FB" if k < 2 else ("#F3F4F6" if k < 4 else "#FDEBD9")
    cell_grid(c, 90, 240, 4, 7, 120, 62, fills, labels, size=22)
    c.text(90, 505, "Columns 1-2: CHROM, POS (kept)", 22, False, PAL["blue"][1])
    c.text(90, 537, "Columns 3-4: REF, ALT (not used by the script)", 22, False, MUTED)
    c.text(560, 537, "Column 5 onward: one genotype per sample", 22, False, PAL["orange"][1])
    c.lines_card(1010, 200, 900, 330, "2  Sample names are replaced", [
        "Samples are renamed by column position:",
        "Sample_1, Sample_2, Sample_3, ...",
        "",
        "The sample name written before '=' in each",
        "cell (for example S1=0/0) is dropped. Match",
        "samples by their column order across the files."], "yellow", tsize=30, bsize=25)

    c.text(90, 590, "3  Rules in standardize_genotype()", 30, True, INK)
    steps = [
        ("Missing?", "empty, '.', or starts with './.'  ->  './.'", "red"),
        ("Drop prefix", "keep the text after the last '='  (S1=0/1 -> 0/1)", "blue"),
        ("Unphase", "replace '|' with '/'  (0|1 -> 0/1)", "blue"),
        ("Need two alleles", "fewer than two parts, or not numbers -> './.'", "red"),
        ("Collapse and sort", "each allele > 0 becomes 1, then sort  (1/0 -> 0/1, 0/2 -> 0/1)", "teal"),
    ]
    y = 650
    for i, (t, b, col) in enumerate(steps):
        c.box(90, y, 1120, 86, col, radius=14)
        c.text(115, y + 14, f"{i + 1}. {t}", 26, True, PAL[col][1])
        c.text(430, y + 16, b, 24, False, INK)
        if i < len(steps) - 1:
            c.arrow((650, y + 86), (650, y + 100), width=3, head=10)
        y += 100
    c.lines_card(1290, 640, 620, 470, "Result: only three states", [
        "0/0   homozygous reference",
        "0/1   heterozygous",
        "1/1   homozygous alternate",
        "./.   missing",
        "",
        "Because any allele > 0 becomes 1,",
        "a multi-allelic call such as 1/2",
        "is read as 1/1."], "green", tsize=30, bsize=25)
    c.save(out("fig02_input_and_standardisation.png"))


# ---------------------------------------------------------------- fig 3
def fig3():
    c = Canvas(2000, 1240, "The 10 mutually exclusive states",
               "Split by whether the WGS call is missing (A) or present (B), then by which of the three calls agree", TAG)
    c.card(700, 170, 600, 90, "Every locus x sample", None, "gray", tsize=30)
    c.arrow((860, 260), (560, 330))
    c.arrow((1140, 260), (1440, 330))
    c.card(180, 335, 760, 80, "A: WGS call is missing  (WGS == './.')", None, "red", tsize=28)
    c.card(1060, 335, 760, 80, "B: WGS call is present  (WGS != './.')", None, "blue", tsize=28)

    pats = [
        ("1", "All equal", "WGS = Capture = Reference", "all three agree"),
        ("2", "WC only", "WGS = Capture,  both differ from Reference", "Reference is the odd one out"),
        ("3", "WR only", "WGS = Reference,  both differ from Capture", "Capture is the odd one out"),
        ("4", "CR only", "Capture = Reference,  both differ from WGS", "WGS is the odd one out"),
        ("5", "All different", "WGS, Capture and Reference all differ", "no two agree"),
    ]
    y0 = 470
    rh = 130
    for i, (n, name, rule, note) in enumerate(pats):
        y = y0 + i * rh
        for side, x, pre, col in (("A", 180, "A", "red"), ("B", 1060, "B", "blue")):
            c.box(x, y, 760, 112, col, radius=14)
            c.text(x + 24, y + 18, f"{pre}{n}_{'Miss' if pre == 'A' else 'Pres'}_" +
                   {"1": "All_Eq", "2": "WC_Only", "3": "WR_Only", "4": "CR_Only", "5": "All_Diff"}[n],
                   27, True, PAL[col][1], mono=True)
            c.text(x + 24, y + 64, rule, 24, False, INK)

    c.arrow((560, 415), (560, 465), width=3, head=10)
    c.arrow((1440, 415), (1440, 465), width=3, head=10)
    c.text(1000, 1135, "WC = WGS and Capture agree; WR = WGS and Reference agree; CR = Capture and Reference agree.  Category names are exactly as written to the output tables.",
           24, False, MUTED, anchor="ma")
    c.save(out("fig03_ten_way_states.png"))


# ---------------------------------------------------------------- fig 4
def fig4():
    c = Canvas(2000, 1120, "Capture-error transition profiling",
               "Module 2 looks only at calls where WGS and the reference agree, but capture disagrees", TAG)
    c.card(120, 200, 1760, 130, "Selection rule in the code",
           "mask = (WGS == Reference) and (WGS != Capture).   Only these locus x sample cells are counted.", "purple", tsize=30, bsize=27)
    cols = [("WGS", "blue", ["0/0", "0/1", "1/1", "./."]),
            ("Reference", "teal", ["0/0", "0/1", "1/1", "./."]),
            ("Capture", "orange", ["0/1", "1/1", "0/1", "0/0"])]
    xs = [200, 560, 920]
    for (t, col, vals), x in zip(cols, xs):
        c.box(x, 410, 300, 330, col)
        c.text(x + 150, 430, t, 30, True, PAL[col][1], anchor="ma")
        for i, v in enumerate(vals):
            c.box(x + 60, 490 + i * 60, 180, 48, "white", radius=8, width=2)
            c.text(x + 150, 514 + i * 60, v, 26, False, INK, mono=True, anchor="mm")
    c.text(650, 770, "Toy example values, not real data", 22, False, MUTED, anchor="ma")
    c.arrow((1230, 575), (1360, 575))
    c.lines_card(1370, 410, 520, 330, "Transition label", [
        "label = WGS + '->' + Capture",
        "",
        "0/0 -> 0/1",
        "0/1 -> 1/1",
        "1/1 -> 0/1",
        "./. -> 0/0"], "green", tsize=30, bsize=25)
    c.card(120, 830, 1760, 200, "Output: [prefix]_Capture_Error_Transitions.tsv",
           "Columns: Sample, Transition, Count.  One row per sample and transition, sorted by Transition then Sample.\n"
           "Sample is the positional name Sample_1, Sample_2, ...  If no cell meets the rule, the table is written empty.",
           "gray", tsize=30, bsize=25)
    c.save(out("fig04_capture_error_transitions.png"))


# ---------------------------------------------------------------- fig 5
def fig5():
    c = Canvas(2000, 1200, "From VCF files to the four output files",
               "Preparation, command line, processing steps and outputs", TAG)
    c.lines_card(80, 180, 560, 300, "1  Prepare three matrices", [
        "bcftools query \\",
        "  -f '%CHROM\\t%POS\\t%REF",
        "     \\t%ALT[\\t%SAMPLE=%GT]\\n'",
        "  input.vcf > matrix.txt",
        "",
        "once for WGS, capture, reference"], "blue", tsize=28, bsize=23, mono=True)
    c.lines_card(720, 180, 560, 300, "2  Run the script", [
        "python TrioConcordance.py",
        "  -w wgs_matrix.txt",
        "  -c cap_matrix.txt",
        "  -r ref_matrix.txt",
        "  -o ./Results   (default)",
        "  -p MyAnalysis  (default Trio)"], "purple", tsize=28, bsize=23, mono=True)
    c.lines_card(1360, 180, 560, 300, "3  Inside the script", [
        "load_data(): shape check,",
        "  standardise, rename samples",
        "run_10way_classification()",
        "run_error_transition_profiling()",
        "export_tables()",
        "export_plot()"], "teal", tsize=28, bsize=23, mono=True)
    c.arrow((640, 330), (715, 330))
    c.arrow((1280, 330), (1355, 330))
    c.arrow((1640, 480), (1640, 560))
    c.elbow([(1640, 560), (1640, 600), (1000, 600), (1000, 640)])
    outs = [
        ("[prefix]_Global_Stats.tsv", "Category, Count\nover all samples and loci", "green"),
        ("[prefix]_Sample_Stats.tsv", "Sample plus one column\nfor each of the 10 states", "green"),
        ("[prefix]_Capture_Error_\nTransitions.tsv", "Sample, Transition, Count", "orange"),
        ("[prefix]_Concordance_\nDistribution.pdf", "stacked bars: share of loci\nin each state, per sample", "blue"),
    ]
    xs = [80, 550, 1020, 1490]
    for (t, b, col), x in zip(outs, xs):
        c.box(x, 660, 430, 230, col)
        yy = 680
        for ln in t.split("\n"):
            c.text(x + 215, yy, ln, 24, True, PAL[col][1], mono=True, anchor="ma")
            yy += 34
        yy = 770 if "\n" not in t else 790
        for ln in b.split("\n"):
            c.text(x + 215, yy, ln, 23, False, INK, anchor="ma")
            yy += 34
        c.arrow((x + 215, 640), (x + 215, 655), width=3, head=10)
    c.d.line((295, 640, 1705, 640), fill="#7B8794", width=4)
    c.lines_card(80, 930, 1840, 190, "Checks before you trust the output", [
        "Same loci and samples in the same order in all three matrices; a shape mismatch stops the run with 'Matrix dimension mismatch'.",
        "The repository defines no pass/fail thresholds; read the category shares as a description of agreement.",
        "Needs Python 3.6+, pandas and matplotlib."], "yellow", tsize=28, bsize=24)
    c.save(out("fig05_pipeline_and_outputs.png"))


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    fig1()
    fig2()
    fig3()
    fig4()
    fig5()
