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
import matplotlib.ticker
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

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
# so o <30,14> nao usa AP_RND_ZERO/AP_WRAP (tese, Tabela 5.1 e legenda da figura de energia)
ROTULO_FMT = {"<30,14>": "<30,14> TRN/SAT"}

plt.rcParams.update({"font.size": 9, "axes.edgecolor": INK_MUTED, "axes.labelcolor": INK_PRIMARY,
                     "xtick.color": INK_PRIMARY, "ytick.color": INK_PRIMARY,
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
               bbox_to_anchor=(0.5, y), labelcolor=INK_PRIMARY)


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
        ax.set_xticks(range(len(FORMATOS)), [ROTULO_FMT.get(f, f) for f in FORMATOS], fontsize=7, rotation=35,
                      ha="right", rotation_mode="anchor")
        ax.set_ylabel(rot)
        ax.set_xlabel("Format")
        eixo(ax)
    axs[0].axhline(2.2, color=INK_MUTED, lw=0.8, ls=(0, (3, 2)))
    axs[0].annotate("static power, about 2.2 W", (0, 2.2), xytext=(0, 3), textcoords="offset points",
                    fontsize=7, color=INK_PRIMARY, va="bottom")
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
    ax.legend(handles=h, frameon=False, fontsize=8, loc="upper left", labelcolor=INK_PRIMARY)
    fig.tight_layout()
    fig.savefig(SAIDA / "vazao.pdf")
    plt.close(fig)


ARQ = {"9090": "TDLA30-5", "4545": "TDLA30-10", "606": "TDLA30-75", "455": "TDLC300-100",
       "152_sistolico": "TDLA30-300", "114_sistolico": "TDLB100-400"}
COR_RECURSO = {"LUT": "#2f6db5", "DSP": "#eda100"}


def recursos():
    """LUT e DSP por arquitetura (faixa entre os formatos), do mesmo CSV da figura da tese."""
    linhas = ler("recursos_faixa_arquitetura_data.csv")
    fig, ax = plt.subplots(figsize=(6.2, 2.7), facecolor=SURFACE)
    for i, c in enumerate(ORDEM):
        for dx, rec in ((-0.13, "LUT"), (0.13, "DSP")):
            r = next(r for r in linhas if ARQ.get(r["arquitetura"]) == c and r["recurso"] == rec)
            lo, hi = float(r["min_pct"]), float(r["max_pct"])
            ax.bar(i + dx, hi - lo, bottom=lo, width=0.22, color=COR_RECURSO[rec], alpha=0.85)
    est = next(r for r in linhas if r["arquitetura"] == "114_sistolico" and r["recurso"].startswith("DSP ("))
    i = ORDEM.index("TDLB100-400")
    ax.plot(i + 0.13, float(est["max_pct"]), marker="x", ms=7, mew=1.6, color=INK_PRIMARY, ls="none")
    ax.annotate("<30,14>, HLS estimate: does not fit", (i + 0.13, float(est["max_pct"])), xytext=(-8, 0),
                textcoords="offset points", ha="right", va="center", fontsize=8, color=INK_PRIMARY)
    ax.axhline(100, color=INK_MUTED, lw=0.8, ls=(0, (3, 2)))
    ax.annotate("100% of the XCU50", (-0.4, 100), xytext=(0, 3), textcoords="offset points",
                fontsize=8, color=INK_PRIMARY, va="bottom")
    ax.set_ylim(0, 135)
    ax.set_xticks(range(len(ORDEM)), [f"{c}\n{TECNICA[c]}" for c in ORDEM], fontsize=7.5)
    ax.set_ylabel("XCU50 utilization (%)")
    eixo(ax)
    h = [Patch(color=COR_RECURSO[r], alpha=0.85, label=f"{r}, range over formats") for r in COR_RECURSO]
    ax.legend(handles=h, frameon=False, fontsize=8, loc="upper left", bbox_to_anchor=(0, 0.7),
              labelcolor=INK_PRIMARY)
    fig.tight_layout()
    fig.savefig(SAIDA / "recursos.pdf")
    plt.close(fig)


# FONTE: tese, RESULTADOS/latencia-vazao.tex (Tabela 5.4, tab:atraso-bloco): coleta e atraso total (maior valor)
COLETA_MS = {"TDLA30-5": 2.000, "TDLA30-10": 2.000, "TDLA30-75": 0.500, "TDLC300-100": 1.250,
             "TDLA30-300": 0.417, "TDLB100-400": 0.313}
TOTAL_MS = {"TDLA30-5": 25.724, "TDLA30-10": 11.186, "TDLA30-75": 2.115, "TDLC300-100": 2.643,
            "TDLA30-300": 0.924, "TDLB100-400": 0.579}


def atraso():
    fig, ax = plt.subplots(figsize=(6.2, 2.7), facecolor=SURFACE)
    x = range(len(ORDEM))
    ax.bar([i - 0.17 for i in x], [COLETA_MS[c] for c in ORDEM], width=0.32, color="#b9b8b2",
           label="noise sample collection")
    ax.bar([i + 0.17 for i in x], [TOTAL_MS[c] for c in ORDEM], width=0.32, color="#2f6db5",
           label="total delay (collection + inversion of the block)")
    ax.axhline(1, color="#d62828", lw=1.2, ls=(0, (4, 2)))
    ax.annotate("1 ms (ITU-R) [17]", (len(ORDEM) - 0.5, 1), xytext=(0, 3), textcoords="offset points",
                ha="right", va="bottom", fontsize=8, color="#d62828")
    ax.set_yscale("log")
    ax.set_ylim(0.1, 60)
    ax.set_yticks([0.1, 1, 10], ["0.1", "1", "10"])
    ax.set_xticks(list(x), [f"{c}\n{TECNICA[c]}" for c in ORDEM], fontsize=7.5)
    ax.set_ylabel("Time (ms)")
    eixo(ax)
    ax.legend(frameon=False, fontsize=8, loc="upper right", labelcolor=INK_PRIMARY)
    fig.tight_layout()
    fig.savefig(SAIDA / "atraso.pdf")
    plt.close(fig)


# Quadrantes da tese (quadrantes_cond_g1), um slide por grandeza. FONTE: analise_potencia_qualidade.py,
# figura_quadrantes_cond e escolha_cond (menor formato com aumento, em 2 casas, ate o limite)
MARCA_FMT = {"<18,8>": "*", "<22,12>": "s", "<24,12>": "d", "<26,12>": "o", "<28,14>": "P", "<30,14>": "X"}
AREA_FMT = {"*": 90, "s": 34, "d": 46, "o": 38, "P": 50, "X": 50}
BAIXA = ("TDLA30-5", "TDLA30-10", "TDLA30-75")
PISO_X = 0.001


def quadrantes(chave, nome, rotulo_y, g=1):
    linhas = [r for r in ler(f"quadrantes_cond_g{g}_data.csv") if r["grandeza"] == chave]
    fig, axs = plt.subplots(1, 2, figsize=(6.4, 2.9), sharey=True, facecolor=SURFACE)
    for ax, iot, titulo in zip(axs, ("", "10"), ("All UE profiles (A to H)", "IoTh of 10 dB (A to D)")):
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_xlim(0.0006, 30)
        ax.axvspan(0.0006, 0.1, color="#e6e5e1", lw=0, zorder=0)
        ax.axvspan(0.1, 3, color="#fde7a6", lw=0, zorder=0)
        ax.axvspan(3, 30, color="#f6c9c6", lw=0, zorder=0)
        for x0, x1, t in ((0.0006, 0.1, "≤ 0.1 dB"), (0.1, 3, "0.1 to 3 dB"), (3, 30, "> 3 dB")):
            ax.text((x0 * x1) ** 0.5, 1.0, t, transform=ax.get_xaxis_transform(), ha="center",
                    va="bottom", fontsize=7.5, color=INK_PRIMARY)
        for c in ORDEM:
            pts = []
            for f in FORMATOS:
                r = next((r for r in linhas if r["ioth_db"] == iot and r["condicao"] == c
                          and r["formato"] == f), None)
                if r and r["valor"] and r["aumento_db_pior_configuracao"]:
                    pts.append((float(r["aumento_db_pior_configuracao"]), float(r["valor"]), f))
            ax.plot([max(p[0], PISO_X) for p in pts], [p[1] for p in pts], color=COR[c], lw=1.4,
                    zorder=4, ls=(0, (3, 2)) if c in BAIXA else "-")
            escolhidos = {next((p[2] for p in pts if round(p[0], 2) <= lim), None) for lim in (3.0, 0.1)}
            for x, y, f in pts:
                x = max(x, PISO_X)
                if f in escolhidos:
                    ax.scatter(x, y, s=130, marker="o", facecolors="none", edgecolors=INK_PRIMARY,
                               linewidths=1.0, zorder=6)
                ax.scatter(x, y, s=AREA_FMT[MARCA_FMT[f]], marker=MARCA_FMT[f], facecolors=COR[c],
                           edgecolors=SURFACE, linewidths=0.5, zorder=5)
        ax.set_xticks([PISO_X, 0.01, 0.1, 1, 3, 10], ["≤ 0.001", "0.01", "0.1", "1", "3", "10"])
        ax.minorticks_off()
        ax.set_title(titulo, fontsize=9, color=INK_PRIMARY, pad=14)
        ax.grid(color="#ffffff", lw=0.6)
        for lado in ("top", "right"):
            ax.spines[lado].set_visible(False)
    pot = chave == "potencia_dinamica_w"
    if pot:
        for ax in axs:
            ax.axhline(2.2, color=INK_PRIMARY, lw=0.8, ls=(0, (1, 1.5)), zorder=3)
    axs[0].set_ylabel(rotulo_y)
    yt = [0.2, 0.5, 1, 2, 5] if pot else [2, 5, 10, 20, 50]
    axs[0].set_yticks(yt, [f"{v:g}" for v in yt])
    axs[0].yaxis.set_minor_locator(matplotlib.ticker.NullLocator())
    axs[0].set_ylim(0.13, 6.5) if pot else axs[0].set_ylim(1.6, 45)
    hc = [Line2D([], [], color=COR[c], lw=1.4, ls=(0, (3, 2)) if c in BAIXA else "-", label=c) for c in ORDEM]
    hf = [Line2D([], [], ls="", marker=MARCA_FMT[f], ms=AREA_FMT[MARCA_FMT[f]] ** 0.5, mfc=INK_SECONDARY,
                 mec=SURFACE, label=ROTULO_FMT.get(f, f)) for f in FORMATOS]
    hf.append(Line2D([], [], ls="", marker="o", ms=9, mfc="none", mec=INK_PRIMARY, label="best trade-off"))
    if pot:
        hc.append(Line2D([], [], color=INK_PRIMARY, lw=0.8, ls=(0, (1, 1.5)), label="static power, 2.2 W"))
    fig.legend(handles=hc, loc="upper left", bbox_to_anchor=(0.765, 0.98), frameon=False, fontsize=6.5,
               title="Test condition", title_fontsize=7, labelcolor=INK_PRIMARY, handlelength=2.2,
               borderpad=0.2, labelspacing=0.3)
    fig.legend(handles=hf, loc="upper left", bbox_to_anchor=(0.765, 0.98 - (0.47 if pot else 0.42)), frameon=False,
               fontsize=6.5, title="Format", title_fontsize=7, labelcolor=INK_PRIMARY, ncol=1,
               handletextpad=0.3, borderpad=0.2, labelspacing=0.25)
    fig.supxlabel("SNR increase over BCD-MMSE float (dB)", x=0.765 / 2 + 0.03, y=0.03, fontsize=8.5)
    fig.tight_layout(rect=(0, 0, 0.765, 1))
    fig.savefig(SAIDA / f"{nome}.pdf")
    plt.close(fig)


# Barras de descentralizacao do grupo 1 (descentralizacao_grupo1 da tese), do CSV de
# software/testes/figuras_descentralizacao.py (--tcc): cada barra na condicao do pior caso
DESC_CSV = AQUI.parents[2] / "software" / "testes" / "resultados" / "5_candidatos" / "modo_fixo_3dB" / \
    "figuras" / "descentralizacao" / "tcc_descentralizacao_data.csv"
COR_DESC, COR_FMT = "#eda100", "#2f6db5"


def descentralizacao():
    with open(DESC_CSV, newline="") as f:
        linhas = [r for r in csv.DictReader(f) if r["grupo"].startswith("G1 ")]
    # colunas: formato de 3 dB so com A a D, de 3 dB com A a H (<24,12>, ou <22,12> na TDLA30-75), de 0,1 dB
    colunas = [("<18,8>\nup to 3 dB, A to D", lambda r: r["formato"] == "<18,8>"),
               ("<24,12> (<22,12> in TDLA30-75)\nup to 3 dB, A to H", lambda r: r["formato"] == "<22,12>"),
               ("<26,12>\nup to 0.1 dB, A to H", lambda r: r["formato"] == "<26,12>")]
    mods = (("16QAM", "16-QAM", ["1A", "1B", "1E", "1F"]), ("QPSK", "QPSK", ["1C", "1D", "1G", "1H"]))
    fig, axs = plt.subplots(2, 3, figsize=(6.4, 3.1), sharex=True, facecolor=SURFACE)
    for i, (mod, rot_mod, letras) in enumerate(mods):
        for j, (titulo, filtro) in enumerate(colunas):
            ax = axs[i][j]
            for y, l in enumerate(letras):
                r = next((r for r in linhas if r["grupo"] == f"G1 {mod}" and r["letra"] == l and filtro(r)), None)
                if r is None:
                    continue
                d, fm = float(r["perda_descentralizacao_db"]), float(r["perda_formato_db"])
                ax.barh(y, d, height=0.6, color=COR_DESC, zorder=3)
                ax.barh(y, fm, left=d, height=0.6, color=COR_FMT, zorder=3)
            ax.set_yticks(range(len(letras)), letras, fontsize=8)
            ax.tick_params(axis="y", length=0, labelleft=(j == 0))
            ax.set_ylim(len(letras) - 0.5, -0.6)
            ax.set_xlim(0, 6.2)
            ax.grid(axis="x", color=GRID, lw=0.6)
            ax.set_axisbelow(True)
            for lado in ("top", "right", "left"):
                ax.spines[lado].set_visible(False)
            if i == 0:
                ax.set_title(titulo, fontsize=8, color=INK_PRIMARY, pad=4)
            if j == 0:
                ax.set_ylabel(rot_mod, fontsize=9, color=INK_PRIMARY)
    axs[1][1].set_xlabel("SNR increase over LMMSE (dB)")
    h = [Patch(color=COR_DESC, label="decentralization: BCD-MMSE float over LMMSE"),
         Patch(color=COR_FMT, label="format: fixed point over float")]
    fig.legend(handles=h, loc="lower center", ncol=2, frameon=False, fontsize=8, labelcolor=INK_PRIMARY)
    fig.tight_layout(rect=(0, 0.07, 1, 1), h_pad=0.6)
    fig.savefig(SAIDA / "descentralizacao.pdf")
    plt.close(fig)


def perfis():
    """Backup: aumento de SNR por perfil de mobilidade (perfis_mobilidade_formatos da tese), so A a H."""
    linhas = [r for r in ler("aumento_snr_perfis_data.csv") if r["configuracoes"] == "A-H"]
    fmts = [f for f in ["<18,8>", "<20,8>", "<22,12>", "<24,12>", "<26,12>", "<28,14>", "<30,14>"]
            if any(r["formato"] == f for r in linhas)]
    fig, axs = plt.subplots(1, 3, figsize=(6.4, 2.9), sharey=True, facecolor=SURFACE)
    for ax, g in zip(axs, ("G1", "G2", "G3")):
        ax.set_xscale("log")
        ax.set_xlim(0.006, 30)
        for lim in (0.1, 3):
            ax.axvline(lim, color=INK_PRIMARY, lw=0.8, ls=(0, (3, 2)))
        for y, f in enumerate(fmts):
            v = {r["perfil"]: max(float(r["pior_aumento_db"]), 0.01) for r in linhas
                 if r["grupo"] == g and r["formato"] == f and r["pior_aumento_db"]}
            if len(v) == 2:
                ax.plot([v["Low mobility"], v["High mobility"]], [y, y], color=INK_MUTED, lw=1, zorder=2)
            if "Low mobility" in v:
                ax.plot(v["Low mobility"], y, "o", mfc=SURFACE, mec=INK_PRIMARY, ms=6, zorder=3)
            if "High mobility" in v:
                ax.plot(v["High mobility"], y, "o", color=INK_PRIMARY, ms=4.5, zorder=4)
        ax.set_yticks(range(len(fmts)), fmts)
        ax.set_ylim(len(fmts) - 0.5, -0.5)
        ax.set_xticks([0.01, 0.1, 1, 3, 10], ["≤ 0.01", "0.1", "1", "3", "10"])
        ax.minorticks_off()
        ax.set_title(f"BS setup {g[1]}", fontsize=9)
        ax.grid(axis="y", color=GRID, lw=0.6)
        for lado in ("top", "right"):
            ax.spines[lado].set_visible(False)
    axs[1].set_xlabel("Worst SNR increase, UE profiles A to H (dB)")
    h = [Line2D([], [], ls="", marker="o", mfc=SURFACE, mec=INK_PRIMARY, ms=6, label="low mobility"),
         Line2D([], [], ls="", marker="o", color=INK_PRIMARY, ms=4.5, label="high mobility"),
         Line2D([], [], color=INK_PRIMARY, lw=0.8, ls=(0, (3, 2)), label="0.1 dB and 3 dB thresholds")]
    fig.legend(handles=h, loc="upper center", ncol=3, frameon=False, fontsize=8, labelcolor=INK_PRIMARY)
    fig.tight_layout(rect=(0, 0, 1, 0.92))
    fig.savefig(SAIDA / "perfis.pdf")
    plt.close(fig)


def etapas():
    """Backup: parte de cada etapa nos recursos e na potencia (etapas_dominantes da tese)."""
    linhas = ler("etapas_dominantes_data.csv")
    arqs = ["Without opt., 16×16", *ORDEM]
    nomes = {"Without opt., 16×16": "Without opt."}
    et = [("lu", "LU", "#2b2070"), ("df", "D and F", "#4a3aa7"), ("fs", "Forward subst.", "#8070d0"),
          ("inv", "Inversion", "#b3a8e6"), ("restante", "Other", "#d9d8d4")]
    fig, axs = plt.subplots(1, 3, figsize=(6.4, 2.9), sharey=True, facecolor=SURFACE)
    for ax, (gr, tit) in zip(axs, (("lut", "LUT"), ("dsp", "DSP"), ("pdin_w", "Dynamic power"))):
        for y, a in enumerate(arqs):
            x = 0
            for e, _, cor in et:
                r = next((r for r in linhas if r["grandeza"] == gr and r["arquitetura"] == a and r["etapa"] == e), None)
                if not r:
                    continue
                v = float(r["media_pct"])
                ax.barh(y, v, left=x, color=cor, height=0.7, edgecolor=SURFACE, lw=0.5)
                if v >= 12:
                    ax.text(x + v / 2, y, f"{v:.0f}", ha="center", va="center", fontsize=7,
                            color="white" if e in ("lu", "df", "fs") else INK_PRIMARY)
                x += v
        ax.set_yticks(range(len(arqs)), [nomes.get(a, a) for a in arqs])
        ax.set_ylim(len(arqs) - 0.5, -0.5)
        ax.set_xlim(0, 100)
        ax.set_title(tit, fontsize=9)
        ax.tick_params(axis="y", length=0)
        for lado in ("top", "right", "left"):
            ax.spines[lado].set_visible(False)
    axs[1].set_xlabel("Share of the total (%), mean over formats")
    h = [Patch(color=c, label=n) for _, n, c in et]
    fig.legend(handles=h, loc="lower center", ncol=5, frameon=False, fontsize=8, labelcolor=INK_PRIMARY)
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    fig.savefig(SAIDA / "etapas.pdf")
    plt.close(fig)


if __name__ == "__main__":
    potencia_energia()
    vazao()
    recursos()
    atraso()
    quadrantes("energia_por_inversao_uj", "quadrantes_energia", "Energy per inversion (µJ)")
    quadrantes("potencia_dinamica_w", "quadrantes_potencia", "Dynamic power (W)")
    descentralizacao()
    quadrantes("energia_por_inversao_uj", "quadrantes_energia_g3", "Energy per inversion (µJ)", g=3)
    quadrantes("potencia_dinamica_w", "quadrantes_potencia_g3", "Dynamic power (W)", g=3)
    perfis()
    etapas()
