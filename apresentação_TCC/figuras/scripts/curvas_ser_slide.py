"""Curvas de SER adaptadas para o slide (16:9): dois paineis da figura curvas_ser_grupos_range_C300
da tese, com letra maior.

Reaproveita a leitura de dados de software/testes/figuras_perfil_estacao.py (mesmos dados da tese)
e salva em figuras/graficos/curvas_ser_slide.pdf.

    cd software/testes && ../simulador/.venv/bin/python \
        ../../apresentação_TCC/figuras/scripts/curvas_ser_slide.py
"""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TESTES = AQUI.parents[2] / "software" / "testes"
sys.path.insert(0, str(TESTES))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

import figuras_perfil_estacao as fp

SAIDA = AQUI.parent / "graficos"
COND = "TDLC300-100"
INK_PRIMARY = "#0b0b0b"
# uma cor por modulacao (pedido da autora, 2026-12-09): faixa, linhas do ponto fixo e pontilhado
# do ponto flutuante na mesma cor; nomes das modulacoes so na legenda; sem verde
COR_MOD = {"QPSK": "#1f5fbf", "16QAM": "#d95f02"}
NOME_MOD = {"QPSK": "QPSK", "16QAM": "16-QAM"}
ESTILO_FLUT = {10: fp.PONTILHADO, 20: (0, (4, 2))}

plt.rcParams.update({"font.size": 9, "pdf.fonttype": 42, "mathtext.default": "regular"})


def carregar_fontes():
    """Monta {grupo: {modulacao: (ser, grade, configuracoes)}} como na tese, sem salvar figuras."""
    capturado = {}
    fp.figura_formatos = lambda *a, **k: None
    fp.figuras_grupo_tese = lambda *a, **k: None
    fp.figuras_todos_grupos = lambda *a, **k: None
    fp.figura_grupos_range = lambda fontes, *a, **k: capturado.setdefault("f", fontes)
    fp.comparar_formatos(fp.carregar(), True)
    return capturado["f"]


def desenhar(ax, fontes_g, fmt, iots):
    """Faixa e curvas de cada modulacao na cor dela, inclusive o pontilhado do ponto flutuante."""
    for mod, f in fontes_g.items():
        n = len(ax.lines)
        fp.painel_range(ax, f, fmt, COND, (fp.CORES_RANGE[mod][0], COR_MOD[mod], fp.CORES_MOD[mod][2]),
                        iots, False, lmmse=False)
        novas = ax.lines[n:]
        # painel_range desenha por ultimo o ponto flutuante, uma linha por IoTh (10 e depois 20):
        # em preto (na cor da modulacao ele sumia sob o ponto fixo), pontilhado 10 dB, tracejado 20 dB
        flut = novas[-len(iots):]
        for ln in novas:
            if ln in flut:
                continue
            ln.set_color(COR_MOD[mod])
            ln.set_markerfacecolor(COR_MOD[mod])
            ln.set_markeredgecolor(COR_MOD[mod])
        for ln, iot in zip(flut, sorted(iots)):
            ln.set_color(INK_PRIMARY)
            ln.set_linestyle(ESTILO_FLUT[iot])


def legenda(fig):
    """Cor = modulacao; estilo (em preto) = ponto fixo ou flutuante e IoTh. A legenda preenche por coluna."""
    qpsk, qam = (Line2D([], [], color=COR_MOD[m], lw=3, label=NOME_MOD[m]) for m in ("QPSK", "16QAM"))
    faixa = Patch(facecolor="#c8c8c8", edgecolor="none", label="fixed point range (link configurations)")
    i10 = Line2D([], [], color=INK_PRIMARY, lw=1.3, label="fixed point, IoTh 10 dB")
    i20 = Line2D([], [], color=INK_PRIMARY, lw=1.3, marker="^", ms=4, label="fixed point, IoTh 20 dB")
    f10 = Line2D([], [], color=INK_PRIMARY, lw=1.1, ls=ESTILO_FLUT[10], label="floating point, IoTh 10 dB")
    f20 = Line2D([], [], color=INK_PRIMARY, lw=1.1, ls=ESTILO_FLUT[20], label="floating point, IoTh 20 dB")
    # colunas: cores e faixa | ponto fixo | ponto flutuante
    fig.legend(handles=[qpsk, qam, faixa, i10, i20, f10, f20], loc="upper center", ncol=3, frameon=False,
               fontsize=7.5, bbox_to_anchor=(0.5, 1.0), labelcolor=INK_PRIMARY, handlelength=2.2,
               columnspacing=2.0)


def backup(fontes):
    """Uma figura por BS setup, com as tres colunas da figura da tese (3 dB A a H, 0,1 dB A a H, 3 dB A a D)."""
    for g in ("G1", "G2", "G3"):
        cols = [(f"Up to 3 dB, A to H, {fp.FORMATOS[fp.fmt_cond(g, COND, 0)][0]}", fp.fmt_cond(g, COND, 0), (10, 20)),
                (f"Up to 0.1 dB, A to H, {fp.FORMATOS[fp.fmt_cond(g, COND, 1)][0]}", fp.fmt_cond(g, COND, 1), (10, 20)),
                (f"Up to 3 dB, A to D, {fp.FORMATOS[fp.FMT_IOT10[g]][0]}", fp.FMT_IOT10[g], (10,))]
        fig, axs = plt.subplots(1, 3, figsize=(6.4, 3.1), facecolor=fp.SURFACE, sharey=True)
        for ax, (titulo, fmt, iots) in zip(axs, cols):
            fp.eixos(ax, grade_x=True, grade_y=True)
            ax.set_yscale("log")
            ax.set_ylim(fp.PISO, 1.5)
            ax.set_xlim(*fp.EIXO)
            desenhar(ax, fontes[g], fmt, iots)
            ax.tick_params(colors=INK_PRIMARY)
            ax.set_xticks(range(-20, 11, 10))
            ax.set_title(titulo, fontsize=8, color=INK_PRIMARY, pad=5)
        axs[1].set_xlabel("SNR (dB)", color=INK_PRIMARY)
        axs[0].set_ylabel("SER", color=INK_PRIMARY)
        legenda(fig)
        fig.tight_layout(rect=(0, 0, 1, 0.83))
        fig.savefig(SAIDA / f"curvas_ser_backup_g{g[1]}.pdf", facecolor=fp.SURFACE)
        plt.close(fig)


def main():
    fontes = carregar_fontes()
    paineis = [("G1", fp.FMT_IOT10["G1"], (10,), "BS setup 1, UE profiles A to D"),
               ("G3", fp.fmt_cond("G3", COND, 0), (10, 20), "BS setup 3, UE profiles A to H")]
    fig, axs = plt.subplots(1, 2, figsize=(6.4, 3.2), facecolor=fp.SURFACE, sharey=True)
    for ax, (g, fmt, iots, titulo) in zip(axs, paineis):
        fp.eixos(ax, grade_x=True, grade_y=True)
        ax.set_yscale("log")
        ax.set_ylim(fp.PISO, 1.5)
        ax.set_xlim(*fp.EIXO)
        desenhar(ax, fontes[g], fmt, iots)
        ax.tick_params(colors=INK_PRIMARY)
        ax.set_xticks(range(-20, 11, 5))
        ax.set_xlabel("SNR (dB)", color=INK_PRIMARY)
        ax.set_title(f"{titulo}, {fp.FORMATOS[fmt][0]}", fontsize=9, color=INK_PRIMARY, pad=5)
    axs[0].set_ylabel("SER", color=INK_PRIMARY)
    legenda(fig)
    fig.tight_layout(rect=(0, 0, 1, 0.83))
    SAIDA.mkdir(exist_ok=True)
    fig.savefig(SAIDA / "curvas_ser_slide.pdf", facecolor=fp.SURFACE)
    print(SAIDA / "curvas_ser_slide.pdf")
    backup(fontes)


if __name__ == "__main__":
    main()
