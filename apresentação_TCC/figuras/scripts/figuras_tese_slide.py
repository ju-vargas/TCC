"""Figuras da tese com o mesmo conteudo e formato, com os pesos do slide das curvas de SER.

Roda o codigo das figuras da tese (software/testes) e, antes de salvar, troca so a aparencia,
no padrao de curvas_ser_slide.py: figura de ~6,4 polegadas de largura (no slide ela aparece a
~70 %, como a das curvas de SER), fonte de 8 a 9 pt, linhas um pouco mais grossas e texto cinza
em preto (o cinza some no projetor). Nada sobrescreve a tese: os PDFs vao para
figuras/graficos/ e os CSVs para uma pasta temporaria.

Tambem gera perfis_mobilidade_slide.pdf: a coluna "UE profiles A to H" da figura
perfis_mobilidade_formatos da tese, com os tres BS setups lado a lado.

    cd software/testes && ../simulador/.venv/bin/python \
        ../../apresentação_TCC/figuras/scripts/figuras_tese_slide.py
"""
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TESTES = AQUI.parents[2] / "software" / "testes"
sys.path.insert(0, str(TESTES))

import matplotlib                                     # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt                       # noqa: E402
from matplotlib.figure import Figure                  # noqa: E402
from matplotlib.lines import Line2D                   # noqa: E402
from matplotlib.patches import FancyArrowPatch        # noqa: E402
from matplotlib.text import Annotation, Text          # noqa: E402

import figuras_analise_grupos as fag                  # noqa: E402
import figuras_potencia_servidor as fps               # noqa: E402
import figura_vazao_arquiteturas as fva               # noqa: E402
import figuras_descentralizacao as fdesc              # noqa: E402
import figuras_perfis_formatos as fpf                 # noqa: E402
from dbp_sim.plotting import SURFACE                  # noqa: E402

SAIDA = AQUI.parent / "graficos"
TEMP = Path(tempfile.mkdtemp(prefix="figuras_tese_slide_"))
CINZA = {"#52514e", "#8a8983", "#7a7974"}
PRETO = "#0b0b0b"
LARGURA = 6.4   # a mesma da figura das curvas de SER do slide

_savefig = Figure.savefig
_alvo = {}   # nome do PDF de saida e estilo da figura atual


def estilo_slide(fig, tamanho, fonte, linha, ajuste=None):
    """Aplica o estilo do slide; fonte e linha sao fatores sobre os valores da tese."""
    fig.set_size_inches(*tamanho)
    for ax in fig.axes:
        ax.tick_params(labelcolor=PRETO)
    for t in fig.findobj(Text):
        t.set_fontsize(t.get_fontsize() * fonte)
        if matplotlib.colors.to_hex(t.get_color()) in CINZA:
            t.set_color(PRETO)
        if t.get_fontweight() in ("light", 300):
            t.set_fontweight("normal")
    for leg in [*fig.legends, *[a.get_legend() for a in fig.axes if a.get_legend()]]:
        for t in leg.get_texts():
            t.set_color(PRETO)
    for ln in fig.findobj(Line2D):
        ln.set_linewidth(ln.get_linewidth() * linha)
        ln.set_markersize(ln.get_markersize() * linha)
    for ax in fig.axes:
        for g in [*ax.get_xgridlines(), *ax.get_ygridlines()]:
            g.set_linewidth(0.6)
    for a in fig.findobj(FancyArrowPatch):
        a.set_linewidth(a.get_linewidth() * linha)
        a.set_mutation_scale(a.get_mutation_scale() * linha)
    if ajuste:
        ajuste(fig)


def savefig_slide(self, fname, *args, **kw):
    """Salva so o PDF, com o estilo do slide, em figuras/graficos/; ignora PNG e outros."""
    if not str(fname).endswith(".pdf"):
        return
    estilo_slide(self, **_alvo["estilo"])
    kw.update(facecolor=SURFACE, bbox_inches="tight", pad_inches=0.06)
    _savefig(self, SAIDA / _alvo["nome"], *args, **kw)
    print(SAIDA / _alvo["nome"])


Figure.savefig = savefig_slide
fag.SAIDA = TEMP
fdesc.TCC = TEMP


def margens(fig, esq, dir, baixo, cima, **kw):
    """subplots_adjust com as margens em polegadas."""
    w, h = fig.get_size_inches()
    fig.subplots_adjust(left=esq / w, right=1 - dir / w, bottom=baixo / h, top=1 - cima / h, **kw)


def ajuste_vazao(fig):
    ax = fig.axes[0]
    margens(fig, 0.9, 1.05, 1.0, 0.06)
    # rotulos numa linha so (em duas, os dois "Without opt." inclinados se encostavam)
    rotulos = [fps.SEM_OPT["32 x 32"], fps.SEM_OPT["16 x 16"], *fps.ORDEM]
    ax.set_xticklabels(rotulos, fontsize=8, rotation=30, ha="right", rotation_mode="anchor")
    ax.set_ylabel("Inversions per second\nat 100 MHz", fontsize=8.5, color=PRETO)
    # nomes das condicoes a direita mais afastados (as linhas ficam mais perto no eixo baixo)
    # tracinhos das pontas (+-0,07) mais largos: nas arquiteturas rapidas a faixa e pequena
    # no eixo log e so o tracinho aparece
    for ln in ax.get_lines():
        x = ln.get_xdata()
        if len(x) == 2 and abs(abs(x[1] - x[0]) - 0.14) < 1e-9:
            c = (x[0] + x[1]) / 2
            ln.set_xdata([c - 0.13, c + 0.13])
    afasta = {"TDLB100-400": 5, "TDLA30-300": -1, "TDLC300-100": 1.5, "TDLA30-75": -5}
    for a in ax.texts:
        if isinstance(a, Annotation) and a.get_text() in afasta:
            a.xyann = (0, afasta[a.get_text()])


def vazao():
    _alvo.update(nome="vazao_arquiteturas_slide.pdf",
                 estilo=dict(tamanho=(LARGURA, 2.75), fonte=1.25, linha=1.2, ajuste=ajuste_vazao))
    fva.main()


def ajuste_recursos(fig):
    ax = fig.axes[0]
    margens(fig, 0.6, 0.06, 1.0, 0.16)
    # tecnica embaixo dos nomes: a tese posiciona em fracao do eixo (-0,17/-0,19); com o eixo
    # mais baixo, a mesma distancia em polegadas
    alt = ax.get_position().height * fig.get_size_inches()[1]
    for a in ax.texts:
        if isinstance(a, Annotation) and a.arrow_patch is not None and a.xycoords == ("data", "axes fraction"):
            a.xy = (a.xy[0], -0.4 / alt)
            a.xyann = (a.xyann[0], -0.4 / alt)
        elif not isinstance(a, Annotation):
            a.set_y(-0.43 / alt)
    fig.legends[0].set_bbox_to_anchor((ax.get_position().x1, 0.0), transform=fig.transFigure)


def recursos():
    _alvo.update(nome="recursos_faixa_arquitetura_slide.pdf",
                 estilo=dict(tamanho=(LARGURA, 2.9), fonte=1.2, linha=1.0, ajuste=ajuste_recursos))
    fps.figura_recursos_faixa("traco")


def ajuste_desc(fig):
    """Disposicao para a figura baixa do slide, com o mesmo conteudo: cabecalho em 2 linhas
    (formato e modo na 1a), modulacao a esquerda das letras, numeros do eixo x so na linha de
    baixo."""
    axs = fig.axes
    ncol = len(axs) // 2
    # limiar de cada coluna (esquerda: caso so com IoTh de 10 dB, 3 dB; meio: 3 dB; direita: 0,1 dB);
    # o modo (o mesmo nas tres) vai para a linha de fonte do slide; a excecao por condicao entra
    # no cabecalho, e o rotulo de cada barra fica so com a condicao
    limiar = ["3 dB", "3 dB", "0.1 dB"]
    for j in range(ncol):
        cab = [a for a in axs[j].texts if isinstance(a, Annotation) and a.xycoords == "axes fraction"]
        fmt, modo, perfis = sorted(cab, key=lambda a: -a.xyann[1])
        # formato das barras desenhadas: o rotulo da barra traz ", <W,I>" quando a condicao dela
        # usa outro formato que nao o da maioria (no G1 a 3 dB, TDLA30-75 com <22,12>, e todas as
        # barras dessa coluna caem nela); o cabecalho mostra o formato das barras, nao o da maioria
        usados = set()
        for ax in (axs[j], axs[ncol + j]):
            for t in ax.texts:
                if isinstance(t, Annotation) and isinstance(t.xycoords, Text):
                    partes = t.get_text().split(", ")
                    usados.add(partes[1] if len(partes) > 1 else fmt.get_text())
        rot_fmt = usados.pop() if len(usados) == 1 else "format of each test condition"
        # cabecalho da coluna (limiar, formato e perfis) embaixo dos graficos da coluna
        # limiar e formato em cinza (pedido da autora), perfis em preto na linha de baixo
        for texto, dy, cor in ((f"{limiar[j]}: {rot_fmt}", -24, "#6b6b6b"),
                               (perfis.get_text(), -35, PRETO)):
            axs[ncol + j].annotate(texto, (0.5, 0), xycoords="axes fraction", xytext=(0, dy),
                                   textcoords="offset points", ha="center", va="top",
                                   fontsize=8.5, color=cor, annotation_clip=False)
        for a in (fmt, modo, perfis):
            a.set_visible(False)
        axs[j].tick_params(axis="x", labelbottom=False)
    for i in range(2):
        ax = axs[i * ncol]
        ax.set_ylabel(ax.get_title(loc="left"), fontsize=8.5, color=PRETO, labelpad=4)
        ax.set_title("", loc="left")
    for ax in axs:
        ax.patch.set_visible(False)   # o rotulo da condicao passa um pouco do painel
        ax.tick_params(axis="both", labelsize=7.5, pad=1.5)
        for t in ax.texts:
            if not isinstance(t, Annotation):
                t.set_fontsize(7)
            elif isinstance(t.xycoords, Text):
                t.set_text(t.get_text().split(",")[0])
                t.set_fontsize(5.5)
                t.set_annotation_clip(False)
    # unidade do eixo x embaixo dos numeros de cada coluna; o que cada barra compara fica na legenda
    for ax in axs[ncol:]:
        ax.set_xlabel("SNR increase [dB]", fontsize=7.5, color=PRETO, labelpad=1)
    margens(fig, 0.62, 0.02, 0.98, 0.08, hspace=0.12, wspace=0.45)
    leg = fig.legends[0]
    for t in leg.get_texts():
        t.set_fontsize(7.5)
    leg.set_bbox_to_anchor((axs[-1].get_position().x1, 0.0), transform=fig.transFigure)


def descentralizacao():
    _alvo.update(nome="descentralizacao_grupo1_slide.pdf",
                 estilo=dict(tamanho=(LARGURA, 2.75), fonte=1.0, linha=1.0, ajuste=ajuste_desc))
    ser = fdesc.carregar()
    topo = fdesc.topo_comum(ser, "pior")
    fdesc.figura_grupo_tcc(ser, "G1", "pior", topo)


def perfis():
    """Coluna "UE profiles A to H" da perfis_mobilidade_formatos da tese, BS setups lado a lado.
    Mesmo painel da tese (fpf.painel): degrade, pontos vazado/cheio por perfil e o triangulo do
    primeiro formato dentro de cada limite."""
    _alvo.update(nome="perfis_mobilidade_slide.pdf",
                 estilo=dict(tamanho=(8.6, 2.7), fonte=1.35, linha=1.2))
    grupos, pc = fpf.dados()
    fig, axs = plt.subplots(1, 3, figsize=(8.6, 2.7), facecolor=SURFACE)
    falhou = False
    for ax, (g, (fmts, subs)) in zip(axs, grupos.items()):
        f_, _ = fpf.painel(ax, pc, fmts, subs["A-H"])
        falhou |= f_
        ax.set_title(f"BS setup {g}", fontsize=8, color=PRETO, pad=4)
    # os formatos sao os mesmos nos tres paineis: nomes so no primeiro, para sobrar largura
    for ax in axs[1:]:
        ax.tick_params(axis="y", labelleft=False)
    axs[1].set_xlabel("Worst SNR increase, UE profiles A to H [dB]", fontsize=7.5, color=PRETO)
    h = [Line2D([], [], marker=m, mfc=face, mec=fpf.COR, ls="none", ms=4, mew=1.1,
                label=f"{nome}: {', '.join(fpf.NOMES.get(c, c) for c in cens)}")
         for nome, cens, m, face in fpf.PERFIS]
    h.append(Line2D([], [], color=PRETO, lw=0.9, ls=(0, (3, 2)), label="0.1 dB and 3 dB thresholds"))
    if falhou:
        h.append(Line2D([], [], marker="x", color=fpf.VERMELHO, ls="none", ms=4, mew=1.1,
                        label="does not reach SER = $10^{-2}$"))
    margens(fig, 0.55, 0.75, 0.95, 0.22, wspace=0.42)
    fag.legenda_quadro(fig, axs[-1], h, ncol=2, fontsize=6.5, columnspacing=1.5)
    fig.savefig(SAIDA / "perfis_mobilidade_slide.pdf")
    plt.close(fig)


if __name__ == "__main__":
    vazao()
    recursos()
    descentralizacao()
    perfis()
