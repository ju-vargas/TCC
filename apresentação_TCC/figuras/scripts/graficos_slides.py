"""Graficos de hardware adaptados para os slides (16:9).

Le os CSVs do servidor 2023.2 em hardware/resultados_servidor/figuras/ (os mesmos dados das
figuras da tese) e salva PDF em figuras/graficos/. Cores e marcadores seguem
software/testes/MANUAL_GRAFICOS.md e figuras_potencia_servidor.py.

    python3 figuras/scripts/graficos_slides.py
"""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

AQUI = Path(__file__).resolve().parent
DADOS = AQUI.parents[2] / "hardware" / "resultados_servidor" / "figuras"
SAIDA = AQUI.parent / "graficos"
SAIDA.mkdir(exist_ok=True)

INK_PRIMARY, INK_SECONDARY, INK_MUTED = "#0b0b0b", "#52514e", "#8a8983"
GRID, SURFACE = "#e4e3df", "#ffffff"
COR = {"TDLA30-5": "#52514e", "TDLA30-10": "#8c5a2e", "TDLA30-75": "#35bcd9",
       "TDLA30-300": "#eb6834", "TDLC300-100": "#4a3aa7", "TDLB100-400": "#d64ad6"}
MARCA = {"TDLA30-5": "o", "TDLA30-10": "<", "TDLA30-75": "s", "TDLA30-300": "D",
         "TDLC300-100": "^", "TDLB100-400": "v"}
ORDEM = ["TDLA30-5", "TDLA30-10", "TDLA30-75", "TDLC300-100", "TDLA30-300", "TDLB100-400"]
TECNICA = {"TDLA30-5": "loop pipelining", "TDLA30-10": "dataflow", "TDLA30-75": "batches",
           "TDLC300-100": "batches", "TDLA30-300": "systolic arrays", "TDLB100-400": "systolic arrays"}
FORMATOS = ["<18,8>", "<22,12>", "<24,12>", "<26,12>", "<28,14>", "<30,14>"]

plt.rcParams.update({"font.size": 9, "axes.edgecolor": INK_MUTED, "axes.labelcolor": INK_SECONDARY,
                     "xtick.color": INK_SECONDARY, "ytick.color": INK_SECONDARY,
                     "pdf.fonttype": 42, "mathtext.default": "regular"})


def ler(nome):
    with open(DADOS / nome, newline="") as f:
        return list(csv.DictReader(f))


def eixo(ax):
    ax.grid(axis="y", color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)


def legenda_condicoes(fig, conds, y=1.0):
    h = [Line2D([], [], color=COR[c], marker=MARCA[c], ms=5, lw=1.4,
                label=f"{c} ({TECNICA[c]})") for c in conds]
    fig.legend(handles=h, loc="upper center", ncol=3, frameon=False, fontsize=8,
               bbox_to_anchor=(0.5, y), labelcolor=INK_SECONDARY)


def potencia_energia():
    linhas = ler("potencia_recursos_lado_data.csv")
    fig, axs = plt.subplots(1, 2, figsize=(6.2, 2.75), facecolor=SURFACE)
    for chave, ax, rot in (("potencia_dinamica_w", axs[0], "Dynamic power (W)"),
                           ("energia_por_inversao_uj", axs[1], "Energy per inversion (µJ)")):
        for c in ORDEM:
            pts = [(FORMATOS.index(r["formato"]), float(r[chave])) for r in linhas
                   if r["condicao"] == c and r["formato"] in FORMATOS and r[chave]]
            pts.sort()
            ax.plot([p[0] for p in pts], [p[1] for p in pts], color=COR[c], marker=MARCA[c],
                    ms=4.5, lw=1.4)
        ax.set_xticks(range(len(FORMATOS)), FORMATOS, fontsize=7, rotation=35, ha="right", rotation_mode="anchor")
        ax.set_ylabel(rot)
        ax.set_xlabel("Format")
        eixo(ax)
    axs[0].axhline(2.2, color=INK_MUTED, lw=0.8, ls=(0, (3, 2)))
    axs[0].annotate("static power, about 2.2 W", (0, 2.2), xytext=(0, 3), textcoords="offset points",
                    fontsize=7, color=INK_SECONDARY, va="bottom")
    legenda_condicoes(fig, ORDEM)
    fig.tight_layout(rect=(0, 0, 1, 0.8))
    fig.savefig(SAIDA / "potencia_energia.pdf")
    plt.close(fig)


def vazao():
    linhas = ler("vazao_arquiteturas_data.csv")
    req = {r["arquitetura_ou_condicao"]: float(r["inversoes_por_s"]) for r in linhas
           if r["tipo"] == "required"}
    fig, ax = plt.subplots(figsize=(6.2, 2.7), facecolor=SURFACE)
    for i, c in enumerate(ORDEM):
        v = [float(r["inversoes_por_s"]) for r in linhas
             if r["tipo"] == "architecture" and r["arquitetura_ou_condicao"] == c and r["inversoes_por_s"]]
        ax.vlines(i, min(v), max(v), color=COR[c], lw=2, alpha=0.85)
        ax.plot([i] * len(v), v, ls="none", color=COR[c], marker=MARCA[c], ms=5)
        ax.plot([i - 0.3, i + 0.3], [req[c]] * 2, color=INK_PRIMARY, lw=1.4)
    ax.set_yscale("log")
    ax.set_ylim(5e3, 3e6)
    ax.set_xticks(range(len(ORDEM)), [f"{c}\n{TECNICA[c]}" for c in ORDEM], fontsize=7.5)
    ax.set_ylabel("Inversions per second")
    eixo(ax)
    h = [Line2D([], [], color=INK_MUTED, marker="o", ms=5, lw=2, label="architecture, one point per format"),
         Line2D([], [], color=INK_PRIMARY, lw=1.4, label="required by the test condition")]
    ax.legend(handles=h, frameon=False, fontsize=8, loc="upper left", labelcolor=INK_SECONDARY)
    fig.tight_layout()
    fig.savefig(SAIDA / "vazao.pdf")
    plt.close(fig)


if __name__ == "__main__":
    potencia_energia()
    vazao()
