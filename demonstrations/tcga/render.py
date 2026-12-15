"""Reproduce the TCGA-LUAD gallery. Python 3.10+, NumPy and Matplotlib."""
import csv
import hashlib
import io
import os
from pathlib import Path
import sys
from urllib.request import urlopen

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "scientific-presenter" / "scripts"))
from palette import mix, palette, outlined

REF = "d5f07cdbc33a25089222f91c6ec07a972da783a4"
URL = f"https://media.githubusercontent.com/media/cBioPortal/datahub/{REF}/public/luad_tcga_pan_can_atlas_2018/"
DIGEST = {
    "patient": "2c347251474ec48a365e9b9dcd3b86a7106a6bbf69469ec4b740ba4d92695df7",
    "sample": "b443896a6aed8256f3aa1b5e2f41e700392c76461be10936d2c344988bc5d84e",
}
STAGES = ["I", "II", "III", "IV"]
THEMES = {"kyoto": "Kyoto University", "pku": "Peking University",
          "harvard": "Harvard University", "cuhk": "Chinese University of Hong Kong"}


def table(key):
    if os.getenv("TCGA_INPUT"):
        raw = (Path(os.environ["TCGA_INPUT"]) / (key + ".tsv")).read_bytes()
    else:
        with urlopen(URL + "data_clinical_" + key + ".txt", timeout=60) as source:
            raw = source.read()
    if hashlib.sha256(raw).hexdigest() != DIGEST[key]:
        raise ValueError("Unexpected source file")
    lines = (line for line in raw.decode().splitlines() if not line.startswith("#"))
    rows = list(csv.DictReader(lines, delimiter="\t"))
    result = {r["PATIENT_ID"]: r for r in rows}
    if len(result) != len(rows):
        raise ValueError("Multiple records per patient")
    return result


def analyze():
    patients, samples = table("patient"), table("sample")
    assert patients.keys() == samples.keys() and len(samples) == 566
    groups = {s: [] for s in STAGES}
    for key, row in patients.items():
        sample = samples[key]
        assert sample["SAMPLE_TYPE"] == "Primary"
        stage = row["AJCC_PATHOLOGIC_TUMOR_STAGE"].removeprefix("STAGE ").rstrip("AB")
        value = sample["ANEUPLOIDY_SCORE"]
        if stage and value:
            groups[stage].append(int(value))
    data = [np.array(groups[k]) for k in STAGES]
    assert list(map(len, data)) == [274, 119, 80, 26]
    rng = np.random.default_rng(20261215)
    bounds = [np.percentile(rng.choice(a, (10000, len(a))).mean(axis=1), [2.5, 97.5])
              for a in data]
    with (HERE / "summary.csv").open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["stage", "n", "q1", "median", "q3", "mean", "mean_ci_low", "mean_ci_high"])
        for stage, a, limits in zip(STAGES, data, bounds):
            w.writerow([stage, len(a), *np.percentile(a, [25, 50, 75]),
                        round(a.mean(), 3), *np.round(limits, 3)])
    return data, bounds


def render(key, data, bounds):
    p = palette(key)
    anchor, ink = p["tab"], p["ink"]
    # Keep stage order and color roles fixed within each themed edition.
    colors = {
        "kyoto": ["#7193B9", p["primary"], p["comparison"], anchor],
        "pku": ["#C68A62", "#B34E3E", "#645977", anchor],
        "harvard": ["#859AA6", p["primary"], "#84426D", anchor],
        "cuhk": ["#549990", p["primary"], "#9875A8", anchor],
    }[key]
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "axes.linewidth": .7,
        "axes.spines.right": False, "axes.spines.top": False, "axes.edgecolor": p["axis"],
        "axes.labelcolor": ink, "xtick.color": ink, "ytick.color": ink, "text.color": ink,
        "pdf.fonttype": 42, "svg.fonttype": "none", "svg.hashsalt": "luad", "axes.labelpad": 3})
    fig, axes = plt.subplots(2, 2, figsize=(180/25.4, 184/25.4))
    fig.subplots_adjust(left=.105, right=.965, bottom=.245, top=.808, hspace=.76, wspace=.40)
    fig.text(.043,.948,"Aneuploidy in lung adenocarcinoma",weight="bold",fontsize=15,color=anchor)
    fig.text(.044,.906,"TCGA PanCancer Atlas     499 primary tumors with a recorded stage and score",fontsize=9)
    a, b, c, d = axes.flat
    x = np.arange(4)
    for ax, letter, title in zip(axes.flat, "abcd", ["Cases by stage", "Score distribution",
                                                    "Cumulative distribution", "Mean score and 95% CI"]):
        ax.text(-.17,1.15,letter,transform=ax.transAxes,fontsize=12,weight="bold",color=anchor)
        ax.text(0,1.15,title,transform=ax.transAxes,fontsize=9.5,weight="bold",color=ink)
        ax.tick_params(length=3, width=.7, pad=3)
    for ax in (a,b,d):
        ax.set_xticks(x, STAGES)
        ax.set_xlim(-.58,3.58)
        ax.set_xlabel("Pathologic stage")
    counts = list(map(len, data))
    a.bar(x, counts, width=.61, color=colors, linewidth=.6,
          edgecolor=[outlined(co, "bar")[1] for co in colors])
    a.set(ylim=(0,323), yticks=[0,100,200,300], ylabel="Cases")
    b.set(ylim=(-1,34), yticks=[0,10,20,30], ylabel="Aneuploidy score")
    c.set(xlim=(-1,33), ylim=(-.02,1.04), xlabel="Aneuploidy score", ylabel="Cases at or below score")
    c.yaxis.set_major_formatter(PercentFormatter(1))
    d.set(ylim=(10,22), yticks=[10,13,16,19,22], ylabel="Aneuploidy score")
    for i, (y, co, ci) in enumerate(zip(data, colors, bounds)):
        a.text(i,len(y)+8,str(len(y)),ha="center",fontsize=8)
        v = b.violinplot(y,[i],widths=.83,showextrema=False,bw_method="scott")["bodies"][0]
        v.set(facecolor=mix(co,"ffffff",.69), edgecolor=co, linewidth=.85, alpha=1)
        lo, med, hi = np.percentile(y,[25,50,75])
        # A fine rim on the interquartile stroke. Butt caps preserve both quartiles.
        for width, shade in [(3.5, outlined(co, "line")[1]), (2.7, co)]:
            b.plot([i,i],[lo,hi],lw=width,color=shade,solid_capstyle="butt")
        b.plot(i,med,"o",ms=4.2,mec=ink,mew=.65,mfc="white")
        xx = np.arange(-1,34)
        c.step(xx,np.searchsorted(np.sort(y),xx,side="right")/len(y),where="post",
               color=co,lw=1.3,ls=["-","--",":","-."][i],label=STAGES[i])
        m = y.mean()
        d.errorbar(i,m,yerr=[[m-ci[0]],[ci[1]-m]],fmt="o",ms=5,capsize=3,lw=1.45,color=co,
                   markeredgecolor=outlined(co)[1],markeredgewidth=.6)
    c.legend(loc="upper left",frameon=False,ncol=2,fontsize=7,handlelength=2,
             columnspacing=.7,handletextpad=.4,borderaxespad=.2)
    fig.text(.044,.142,"Figure 1.  Aneuploidy scores overlap across pathologic stages.",weight="bold",fontsize=9,color=anchor)
    fig.text(.044,.116,"a, One primary tumor per patient. Of 566 cases, 67 lacked stage or score.  b, Violins show smoothed\nscore distributions. Circles mark medians and thick lines span the middle 50%.  c, Steps show the\nobserved cumulative proportions.  d, Points show means with 95% percentile bootstrap confidence\nintervals from 10,000 resamples within each stage. Stage IV includes only 26 cases.",va="top",fontsize=7.7,linespacing=1.24)
    fig.text(.044,.022,"Analysis of TCGA Research Network data via cBioPortal, LUAD PanCancer Atlas",fontsize=7,color=p["muted"])
    for fmt in ("png","pdf","svg"):
        metadata = {"CreationDate":None} if fmt=="pdf" else {"Date":None} if fmt=="svg" else {}
        fig.savefig(HERE/(key+"."+fmt),dpi=600,metadata=metadata)
    # Each thumbnail is a direct rendering of one panel at publication scale.
    from matplotlib.transforms import Bbox
    idx = list(THEMES).index(key)
    x0, y0, w, h = axes.flat[idx].get_position().bounds
    area = Bbox.from_extents(x0-.091, y0-.087, x0+w+.022, y0+h+.065)
    fig.savefig(HERE/(key+"-panel.png"), bbox_inches=area.transformed(fig.transFigure).transformed(fig.dpi_scale_trans.inverted()), dpi=260)
    svg = HERE / (key + ".svg")
    svg.write_text("\n".join(line.rstrip() for line in svg.read_text().splitlines()) + "\n")
    plt.close(fig)


if __name__ == "__main__":
    data, bounds = analyze()
    for theme in THEMES:
        render(theme, data, bounds)
