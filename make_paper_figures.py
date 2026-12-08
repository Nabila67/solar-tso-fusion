"""Draw the publication figures (Figs. 1-4) from the files written by Solar_TSO_Fusion_pipeline.ipynb.

Usage:  python make_paper_figures.py [results_dir] [output_dir]     (defaults: results figures)
"""
import os, sys
RESULTS = sys.argv[1] if len(sys.argv) > 1 else "results"
OUT = sys.argv[2] if len(sys.argv) > 2 else "figures"
os.makedirs(OUT, exist_ok=True)
import pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
plt.rcParams.update({"font.family": "DejaVu Serif", "mathtext.fontset": "dejavuserif",
                     "axes.spines.top": False, "axes.spines.right": False})
R = os.path.join(RESULTS, ""); H = ["15 min", "1 h", "3 h", "6 h"]

# ---------- Fig. 1 architecture with notation matching Eqs. (1)-(6)
fig, ax = plt.subplots(figsize=(8.2, 4.0)); ax.axis("off"); ax.set_xlim(0, 100); ax.set_ylim(0, 54)
def box(x, y, w, h, t, fc, fs=6.8):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.3,rounding_size=1", fc=fc, ec="#333", lw=0.8))
    ax.text(x + w / 2, y + h / 2, t, ha="center", va="center", fontsize=fs, linespacing=1.45)
def arr(x1, y1, x2, y2, c="#333", ls="-"):
    ax.annotate("", (x2, y2), (x1, y1), arrowprops=dict(arrowstyle="->", lw=0.9, color=c, ls=ls))
box(0.5, 37, 22, 12, "Real-time measured PV\nclear-sky index $k^{\\mathrm{rt}}$, $t-95,\\dots,t$\n+ clear-sky LF $y^{\\mathrm{cs}}$,\nsolar elevation", "#e8f1fa")
box(0.5, 3, 22, 12, "Elia day-ahead forecast\n$k^{\\mathrm{DA}}$, $t-95,\\dots,t+24$\n(issued before $t$)\n+ disagreement $d$, availability", "#fdf0e0")
box(26.5, 39, 12.5, 8, "Causal TCN\n6 dilated blocks", "#cfe2f3"); box(26.5, 5, 12.5, 8, "Non-causal TCN\n6 dilated blocks", "#fbdcb4")
ax.text(41, 44.5, "$\\mathbf{z}^{\\mathrm{m}}_t$", fontsize=8); ax.text(41, 10.5, "$\\mathbf{z}^{\\mathrm{o}}_{t,h}$", fontsize=8)
box(46.5, 38.5, 21, 9, "Measurement head, Eq. (3)\n$\\hat{k}^{\\mathrm{m}}_{t+h\\mid t} = k^{\\mathrm{rt}}_t + f_{\\mathrm{m}}(\\cdot)$", "#cfe2f3")
box(46.5, 4.5, 21, 9, "Operator head, Eq. (4)\n$\\hat{k}^{\\mathrm{o}}_{t+h\\mid t} = k^{\\mathrm{DA}}_{t+h} + f_{\\mathrm{o}}(\\cdot)$", "#fbdcb4")
box(46.5, 19.5, 21, 13, "State gate, Eq. (6)\n$\\alpha_{t,h} = \\sigma\\left(g(\\mathbf{s}_{t,h}, \\mathbf{e}_h)\\right)$\n$\\mathbf{s}_{t,h} = (v_t,\\ d_{t+h},\\ \\sin\\theta_{t+h})$", "#e2efda")
box(71.5, 20, 14, 12, "Mixing, Eq. (5)\n$\\hat{k}_{t+h\\mid t}$", "#eeeeee", 7)
box(89, 20, 10.5, 12, "Eq. (2)\n$\\hat{y}_{t+h\\mid t}$\n$h \\in \\{1,4,12,24\\}$", "#ffffff", 6.4)
arr(23, 43, 26.5, 43); arr(39, 43, 46.5, 43); arr(23, 9, 26.5, 9); arr(39, 9, 46.5, 9)
arr(23, 38, 46.5, 29, "#1b7837", "--"); arr(23, 14, 46.5, 23, "#1b7837", "--")
ax.text(26, 30.5, "$v_t$, $\\sin\\theta$", fontsize=7, color="#1b7837"); ax.text(26, 19.5, "$d_{t+h}$", fontsize=7, color="#1b7837")
arr(67.5, 43, 74, 32.3); arr(67.5, 9, 74, 19.7); arr(67.5, 26, 71.5, 26); arr(85.5, 26, 89, 26)
ax.text(50, 52.5, "All inputs restricted to information available at forecast origin $t$", fontsize=7.2, style="italic", ha="center")
fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig1_architecture.png"), dpi=300)

# ---------- Fig. 3 and Fig. 4 with math labels
g = pd.read_csv(R + "gate_alpha_test.csv")
fig, ax = plt.subplots(figsize=(6.2, 3.3)); cols = {"clear": "#f2c14e", "mixed": "#7fb3d5", "overcast": "#5d6d7e"}
for i, reg in enumerate(cols):
    data = [g[(g.horizon == h) & (g.regime == reg)].alpha for h in H]
    bp = ax.boxplot(data, positions=np.arange(4) + (i - 1) * 0.25, widths=0.22, patch_artist=True, showfliers=False, medianprops=dict(color="k"))
    for b in bp["boxes"]: b.set_facecolor(cols[reg])
ax.set_xticks(range(4)); ax.set_xticklabels(H); ax.set_ylim(0, 1); ax.set_xlabel("Forecast horizon")
ax.set_ylabel("Gate weight $\\alpha_{t,h}$ (measurement branch)")
ax.legend([plt.Rectangle((0, 0), 1, 1, fc=c) for c in cols.values()], [f"{k} days" for k in cols], fontsize=7, frameon=False)
fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig3_gate_horizon.png"), dpi=300)

fig, axs = plt.subplots(1, 2, figsize=(7, 3), sharey=True); c4 = ["#2166ac", "#1b7837", "#e08214", "#b2182b"]
for ax, col, lab in zip(axs, ["variability", "spread"],
                        ["Recent variability $v_t$ (std of $k^{\\mathrm{rt}}$, last hour)",
                         "Operator disagreement $d_{t+h}$ (fraction of capacity)"]):
    for h, c in zip(H, c4):
        x = g[g.horizon == h]; q = pd.qcut(x[col].rank(method="first"), 10, labels=False)
        m = x.groupby(q).agg(x=(col, "mean"), a=("alpha", "mean")); ax.plot(m.x, m.a, marker="o", ms=3, color=c, label=h)
    ax.set_xlabel(lab, fontsize=8)
axs[0].set_ylabel("Mean $\\alpha_{t,h}$ (decile bins)"); axs[1].legend(fontsize=7, frameon=False, title="Horizon", title_fontsize=7)
axs[0].set_title("(a)", fontsize=9, loc="left"); axs[1].set_title("(b)", fontsize=9, loc="left")
fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig4_gate_state.png"), dpi=300)


# ---------- Fig. 2 skill relative to Elia's day-ahead forecast
s = pd.read_csv(R + "metrics_summary.csv")
fig, ax = plt.subplots(figsize=(6.2, 3.6))
sty = [("persistence", "#444444", ".", 1.0, "Smart persistence", 1), ("concat", "#999999", "D", 1.0, "Concatenation", 2),
       ("attn", "#c2a5cf", "v", 1.0, "Attention fusion", 2), ("glu", "#9970ab", "^", 1.0, "GLU fusion", 2),
       ("static", "#7fbf7b", "s", 1.2, "Static per-horizon weight", 3), ("meas", "#2166ac", "o", 1.2, "Measurement TCN only", 3),
       ("oper", "#e08214", "o", 1.2, "Operator TCN only", 3), ("lightgbm", "#b2182b", "x", 1.4, "LightGBM", 4),
       ("gate", "#1b7837", "o", 2.6, "State-dependent gate (ours)", 5)]
for m, c, mk, lw, lab, z in sty:
    y = s[s.model == m].set_index("horizon").reindex(H)["skill_elia"].values * 100
    ax.plot(H, np.where(y < -60, np.nan, y), marker=mk, color=c, lw=lw, label=lab, ms=4, zorder=z)
r = s.set_index(["model", "horizon"])["nRMSE_mean"]
mr = 100 * (1 - r[("elia_mostrecent_ref", "1 h")] / r[("elia_dayahead", "1 h")])
ax.axhline(mr, color="#e08214", ls=":", lw=1); ax.text(3.05, mr + 2, "Elia most-recent (reference)", fontsize=7, color="#e08214", ha="right")
ax.axhline(0, color="k", lw=0.8); ax.set_ylim(-20, 95)
ax.set_ylabel("Skill vs Elia day-ahead (%, RMSE)"); ax.set_xlabel("Forecast horizon")
pers = s[s.model == "persistence"].set_index("horizon")["skill_elia"] * 100
ax.text(1.2, -16, f"smart persistence: {pers['3 h']:.0f} % at 3 h, {pers['6 h']:.0f} % at 6 h (off scale)", fontsize=6.5, color="#444")
h_, l_ = ax.get_legend_handles_labels(); ax.legend(h_[::-1], l_[::-1], fontsize=6.6, ncol=2, frameon=False, loc="upper right", bbox_to_anchor=(1, 0.9))
fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig2_skill.png"), dpi=300)
print("figures written to", OUT)
