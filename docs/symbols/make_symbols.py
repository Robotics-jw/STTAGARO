"""Typeset the README symbol list as SVG images, in the fonts of the paper.

The paper uses the IEEEtran journal class at 10 pt: Times text, Computer
Modern math, and the macros copied below.  Every formula of the symbol list
is typeset with exactly that setup, scaled to GitHub's text size, and saved
twice, in GitHub's light-theme and dark-theme text colors.  The README tables
between the markers

    <!-- symbols:start -->  ...  <!-- symbols:end -->

are then regenerated to show them.

Alignment.  Every image carries align="middle", which centers it on the
baseline of the surrounding text.  A formula inside a sentence is therefore
padded to equal height above and below its math baseline.  Table cells are
centered vertically, each on its own, so a symbol is padded unequally: its
baseline lies below the image center by just the amount that puts it level
with the baseline of the text in the neighboring cell.  The amount follows
from the descender room of GitHub's text line (DESCENT) and from the tallest
inline formula of that row; formula heights are measured in a first pass.

Requires pdflatex and pdftocairo on the PATH.
Usage, from the repository root:  python docs/symbols/make_symbols.py
"""
import html
import pathlib
import re
import subprocess
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
README = next(p for p in (ROOT / "ReadMe.md", ROOT / "README.md") if p.exists())

SCALE = 1.8  # 10 pt paper glyphs -> 18 px, the size of GitHub's 16 px text
THEMES = {"light": "#1f2328", "dark": "#e6edf3"}  # GitHub's default text colors
PAD = 1.5      # px of room above and below the ink of each formula
DESCENT = 6.0  # px from the baseline to the bottom of GitHub's 16/24 px text line

# (id, symbol, meaning) in the paper's notation; $...$ in a meaning is math.
GROUPS = [
    ("Kinematics and configuration space", [
        ("k01", r"n,\ m,\ r", r"number of DOF, task dimension, and redundancy $r=n-m$"),
        ("k02", r"\mathcal{Q},\ \boldsymbol{q}\in\R^{n}", r"configuration space and a joint configuration"),
        ("k03", r"\mathcal{Q}_{\mathrm{adm}}", r"admissible set imposed by the joint limits"),
        ("k04", r"f,\ \mathbf{J}(\boldsymbol{q})", r"forward kinematics map and its Jacobian"),
        ("k05", r"\mathbf{N}(\boldsymbol{q})", r"orthonormal basis of $\Ker\mathbf{J}(\boldsymbol{q})$"),
        ("k06", r"L_m", r"singular variety, where $\rank\mathbf{J}(\boldsymbol{q})<m$"),
        ("k07", r"\boldsymbol{x}(t),\ t\in[t_0,t_f]", r"task trajectory"),
        ("k08", r"\mathcal{O},\ \sigma_{\mathrm{safe}}", r"obstacle set and safety margin"),
        ("k09", r"d(\boldsymbol{q},\mathcal{O})", r"robot-body clearance"),
    ]),
    ("Topological level", [
        ("t01", r"\SMM_{\boldsymbol{x}}", r"self-motion set, the fiber $f^{-1}(\boldsymbol{x})$"),
        ("t02", r"M^{(\zeta)}_{\boldsymbol{x}},\ B(\boldsymbol{x})", r"SMM branch $\zeta$ and the number of branches"),
        ("t03", r"\STESMM,\ \STESMM^{\mathrm{reg}}", r"STESMM and its regular part"),
        ("t04", r"t_c", r"critical time"),
        ("t05", r"\Sigma_{t_c}", r"singular part of the critical fiber"),
        ("t06", r"\mathrm{MP}_{t_c},\ \mathrm{MP}^{\star}_{t_{c,i}}", r"manifold portion and its gluing component"),
        ("t07", r"\mathcal{C},\ \mathfrak{c}", r"C-bundle and C-bundle chain"),
        ("t08", r"\mathcal{C}_{\mathrm{chain}}", r"geometric realization of a C-bundle chain"),
        ("t09", r"G=(V,E)", r"C-bundle DAG"),
        ("t10", r"V_{\mathrm{src}},\ V_{\mathrm{snk}}", r"source and sink C-bundle sets"),
        ("t11", r"\mathcal{P},\ L", r"set of feasible C-bundle chains and their number $L=|\mathcal{P}|$"),
    ]),
    ("Discretization", [
        ("d01", r"k,\ t_\kappa,\ T_s", r"number of sampling instants, their times, and the time step"),
        ("d02", r"\Delta q_a", r"sampling step along redundant coordinate $a$"),
        ("d03", r"N_{s,a}", r"number of samples along redundant coordinate $a$"),
        ("d04", r"K", r"KNN neighbor count for branch segmentation"),
        ("d05", r"d_{\mathrm{th}},\ \omega_t", r"spatiotemporal proximity threshold and its temporal weight"),
    ]),
    ("Differential-geometric level", [
        ("g01", r"\mathcal{N},\ \mathcal{N}^{(\ell)}", r"C-bundle chain manifold, the product of the time-ordered SMM branches $M_{i,h}$; that of chain $\ell$"),
        ("g02", r"\widetilde{\mathcal{N}}", r"enlarged domain of the convergence analysis (Section IV-E4)"),
        ("g03", r"\mathbf{M}(\boldsymbol{q}),\ \epsilon", r"mass matrix of the null-space-aligned metric and its regularization parameter"),
        ("g04", r"\mathcal{J},\ \mathcal{J}_m,\ \mathcal{J}^{*}", r"cost, manipulability cost, and near-optimal cost"),
        ("g05", r"\boldsymbol{\varphi},\ \mathbf{V},\ \mathbf{D}", r"stacked joint configurations, velocity operator, and first-difference matrix"),
        ("g06", r"\grad\mathcal{J},\ \Hess\mathcal{J}", r"Riemannian gradient and Hessian"),
        ("g07", r"R_x,\ \Proj_{M_{i,h}}", r"retraction and projection onto SMM branch $M_{i,h}$"),
        ("g08", r"x_\nu,\ \boldsymbol{\eta}_\nu", r"iterate $\nu$ and its step"),
        ("g09", r"\Delta,\ \Delta_\nu,\ \bar{\Delta},\ \Delta_0,\ \Delta_{\min}", r"trust-region radius (generic and at iterate $\nu$), its maximum, initial value, and minimum"),
        ("g10", r"\rho_\nu,\ \rho'", r"ratio of actual to predicted decrease and acceptance threshold"),
        ("g11", r"\delta_q", r"per-time-index null-space displacement that sets $\bar{\Delta}=\delta_q\sqrt{kr}$"),
        ("g12", r"\varepsilon_g,\ \varepsilon_R", r"gradient tolerance and retraction residual tolerance"),
        ("g13", r"\theta_\nu,\ \bar{\theta}", r"tCG forcing tolerance and its cap"),
        ("g14", r"r_{\mathrm{tub}},\ \delta_{\min}", r"uniform tubular radius and least branch separation"),
    ]),
]

PREAMBLE = r"""\documentclass[10pt,multi=sym,border={1pt 0pt}]{standalone}
\usepackage{amsmath,amsfonts,amssymb}
\usepackage{graphicx}
\renewcommand{\rmdefault}{ptm}% as IEEEtran: Times text, Computer Modern math
% macros of the paper
\newcommand{\R}{\mathbb{R}}
\newcommand{\SMM}{\mathcal{M}}
\newcommand{\STESMM}{\mathcal{D}}
\newcommand{\grad}{\mathrm{grad}}
\newcommand{\Proj}{\mathrm{Proj}}
\newcommand{\Ker}{\ker}
\newcommand{\Hess}{\mathrm{Hess}}
\DeclareMathOperator{\rank}{rank}
% one formula per page, scaled, with \symU above and \symL below its baseline
\newsavebox{\symbox}
\newcommand{\symset}[3]{\gdef\symid{#1}\gdef\symU{#2}\gdef\symL{#3}}
\newcommand{\finishsym}{%
  \sbox{\symbox}{\scalebox{@SCALE@}{\usebox{\symbox}}}%
  \typeout{SYMDIM \symid\space\the\ht\symbox\space\the\dp\symbox}%
  \rule[-\symL pt]{0pt}{\dimexpr\symU pt+\symL pt\relax}\usebox{\symbox}}
\newenvironment{sym}{\begin{lrbox}{\symbox}$}{$\end{lrbox}\finishsym}
\begin{document}
"""

MATH = re.compile(r"\$(.+?)\$")


def formulas():
    """Every formula to typeset, as (file id, LaTeX)."""
    out = []
    for _, rows in GROUPS:
        for sid, symbol, meaning in rows:
            out.append((sid, symbol))
            out.extend((f"{sid}m{j}", m) for j, m in enumerate(MATH.findall(meaning), start=1))
    return out


def typeset(tmp, items, geometry):
    """Typeset items as pages of symbols.pdf; return {id: (height, depth)}."""
    body = "".join(f"\\symset{{{fid}}}{{{geometry.get(fid, (0, 0))[0]:.3f}}}"
                   f"{{{geometry.get(fid, (0, 0))[1]:.3f}}}"
                   f"\\begin{{sym}}{latex}\\end{{sym}}\n" for fid, latex in items)
    (tmp / "symbols.tex").write_text(PREAMBLE.replace("@SCALE@", str(SCALE)) + body
                                     + "\\end{document}\n", encoding="utf-8")
    subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "symbols.tex"],
                   cwd=tmp, check=True, stdout=subprocess.DEVNULL)
    log = (tmp / "symbols.log").read_text(encoding="latin-1")
    dims = re.findall(r"SYMDIM (\S+) ([\d.]+)pt ([\d.]+)pt", log)
    return {fid: (float(h), float(d)) for fid, h, d in dims}


def layout(dims):
    """Room above and below the baseline of every image, as {id: (up, down)}."""
    geometry = {}
    for _, rows in GROUPS:
        for sid, _, meaning in rows:
            inline = [f"{sid}m{j}" for j in range(1, len(MATH.findall(meaning)) + 1)]
            for fid in inline:
                half = max(dims[fid]) + PAD
                geometry[fid] = (half, half)
            low = max([DESCENT] + [geometry[fid][1] for fid in inline])
            h, d = dims[sid]
            # image of height T, centered on the cell's text baseline, with its
            # math baseline (T/2 - low)/2 below its center
            T = max(4 / 3 * (h + PAD + low / 2), 4 * (d + PAD - low / 2), 2 * low)
            shift = (T / 2 - low) / 2
            geometry[sid] = (T / 2 + shift, T / 2 - shift)
    return geometry


def build_svgs(items):
    dirs = {theme: HERE / theme for theme in THEMES}
    for d in dirs.values():
        d.mkdir(exist_ok=True)
        for old in d.glob("*.svg"):
            old.unlink()
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        geometry = layout(typeset(tmp, items, {}))
        typeset(tmp, items, geometry)
        for page, (fid, _) in enumerate(items, start=1):
            svg = tmp / f"{fid}.svg"
            subprocess.run(["pdftocairo", "-svg", "-f", str(page), "-l", str(page),
                            str(tmp / "symbols.pdf"), str(svg)], check=True)
            black = svg.read_text(encoding="utf-8")
            if "rgb(0%, 0%, 0%)" not in black:
                raise RuntimeError(f"{fid}: unexpected color encoding")
            for theme, color in THEMES.items():
                (dirs[theme] / svg.name).write_text(black.replace("rgb(0%, 0%, 0%)", color),
                                                    encoding="utf-8", newline="\n")
    return geometry


def image(fid, latex):
    alt = html.escape(latex, quote=True).replace("|", "&#124;")
    return (f'<picture><source media="(prefers-color-scheme: dark)" srcset="docs/symbols/dark/{fid}.svg">'
            f'<img src="docs/symbols/light/{fid}.svg" alt="{alt}" align="middle"></picture>')


def tables():
    parts = []
    for title, rows in GROUPS:
        parts.append(f"### {title}\n\n| Symbol | Meaning |\n|:--|:--|")
        for sid, symbol, meaning in rows:
            count = iter(range(1, 100))
            text = MATH.sub(lambda m: image(f"{sid}m{next(count)}", m.group(1)), meaning)
            parts.append(f"| {image(sid, symbol)} | {text} |")
        parts.append("")
    return "\n".join(parts)


def update_readme():
    text = README.read_text(encoding="utf-8")
    start, end = "<!-- symbols:start -->", "<!-- symbols:end -->"
    head, rest = text.split(start, 1)
    _, tail = rest.split(end, 1)
    README.write_text(head + start + "\n\n" + tables() + "\n" + end + tail,
                      encoding="utf-8", newline="\n")


if __name__ == "__main__":
    for fid, (up, down) in build_svgs(formulas()).items():
        print(f"{fid:6s} up {up:5.1f}  down {down:5.1f}")
    update_readme()
