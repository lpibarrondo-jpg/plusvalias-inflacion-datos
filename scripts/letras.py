"""Gráfico 10 (7 en el artículo): Letras del Tesoro a 12 meses: rentabilidad real después del IRPF, subasta a subasta.
Las tenencias de los hogares se calculan para el texto del artículo, no se dibujan.

Tipos: Banco de España, cuadro ti_1_4 (mercado primario, Letras a 12 meses, tipo marginal de cada subasta).
Tenencias de hogares: Banco de España, Boletín Estadístico, cuadro 22.3 (Letras, cartera firme por tenedores,
hogares e ISFLSH, valor facial). Inflación: INE, IPC del mes de la subasta al mismo mes del año siguiente.
IRPF: 19 % (primer tramo de la base del ahorro). Rendimiento de la letra = tipo × 364/360.

Uso: python scripts/letras.py
"""
import csv, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from graficos import plt, RAIZ, SALIDA, REPO, NARANJA, RAMPA, TINTA, TINTA2, MUTED, GRID, IDX, es, pie
import matplotlib.dates as mdates
from datetime import date

BDE = RAIZ / "data" / "raw" / "bde"
MESES = {"ENE": 1, "FEB": 2, "MAR": 3, "ABR": 4, "MAY": 5, "JUN": 6, "JUL": 7, "AGO": 8, "SEP": 9, "OCT": 10, "NOV": 11, "DIC": 12}
TIPO_IRPF = 0.19
DESDE = date(2022, 5, 1)  # primera subasta a 12 meses con tipo positivo tras años de tipos negativos

def subastas():
    filas = open(BDE / "ti_1_4_letras_subastas_tipo_marginal.csv", encoding="latin-1").read().splitlines()
    out = []
    for r in csv.reader(filas[6:]):
        if len(r) > 4 and r[0][:2].isdigit():
            try: v = float(r[4])
            except ValueError: continue
            d, m, y = r[0].split(); out.append((date(int(y), MESES[m], int(d)), v))
    return out

def hogares():
    filas = open(BDE / "be2203_letras_tenedores.csv", encoding="latin-1").read().splitlines()
    cab = next(csv.reader([filas[3]]))
    col = next(i for i, c in enumerate(cab) if "Hogares" in c)
    out = []
    for r in csv.reader(filas[6:]):
        if len(r) > col and r[0][:3] in MESES:
            try: out.append((date(int(r[0][-4:]), MESES[r[0][:3]], 15), float(r[col]) / 1e9))
            except ValueError: pass
    return out

def mes_mas(d, k):
    t = d.year * 12 + d.month - 1 + k
    return f"{t // 12}-{t % 12 + 1:02d}"

def tabla():
    filas = []
    for d, tipo in subastas():
        fin = mes_mas(d, 12)
        if d < DESDE or fin not in IDX: continue
        infl = IDX[fin] / IDX[f"{d.year}-{d.month:02d}"] - 1
        rend = tipo / 100 * 364 / 360
        antes = (1 + rend) / (1 + infl) - 1
        despues = (1 + rend * (1 - TIPO_IRPF)) / (1 + infl) - 1
        cat = ("pérdida real antes de impuestos" if antes <= 0 else
               "ganancia real convertida en pérdida por el IRPF" if despues <= 0 else "ganancia real tras impuestos")
        filas.append(dict(fecha_subasta=d.isoformat(), tipo_marginal=tipo, rendimiento=round(rend, 5), inflacion_12m=round(infl, 5),
                          real_antes_irpf=round(antes, 5), real_despues_irpf=round(despues, 5),
                          irpf_sobre_ganancia_real=round(rend * TIPO_IRPF / antes, 3) if antes > 0 else None, categoria=cat))
    with open(RAIZ / "data" / "processed" / "grafico10_letras_12m.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=filas[0].keys()); w.writeheader(); w.writerows(filas)
    return filas

def grafico(filas, hog):
    """Una barra por subasta: lo que ganó o perdió el ahorrador en poder adquisitivo después del IRPF."""
    from matplotlib.patches import Patch
    COL = {"pérdida real antes de impuestos": TINTA2, "ganancia real convertida en pérdida por el IRPF": NARANJA,
           "ganancia real tras impuestos": RAMPA[1]}
    MESL = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
    MES = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]
    fig, ax = plt.subplots(figsize=(13, 7.8), dpi=150)
    fig.subplots_adjust(left=0.08, right=0.97, top=0.71, bottom=0.2)
    xs = list(range(len(filas)))
    ys = [f["real_despues_irpf"] * 100 for f in filas]
    ax.bar(xs, ys, width=0.78, color=[COL[f["categoria"]] for f in filas], zorder=3)
    ax.axhline(0, color=TINTA, lw=1.2, zorder=4)
    ax.set_ylim(min(ys) - 0.3, 2.9); ax.set_yticks([-3, -2, -1, 0, 1])
    etiquetas = []
    for k, f in enumerate(filas):
        d = date.fromisoformat(f["fecha_subasta"])
        etiquetas.append(f"{MES[d.month - 1]}\n{d.year}" if k == 0 or k > 3 and d.month in (1, 7) and date.fromisoformat(filas[k - 1]["fecha_subasta"]).month != d.month else "")
    ax.set_xticks(xs); ax.set_xticklabels(etiquetas, fontsize=10.5)
    ax.tick_params(axis="x", length=0); ax.set_xlim(-0.8, len(filas) - 0.2)
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{es(v)} %"))
    ax.grid(axis="y", color=GRID, lw=0.8, zorder=0); ax.tick_params(axis="y", labelsize=10.5, length=0)
    for s_ in ("top", "right", "left", "bottom"): ax.spines[s_].set_visible(False)
    ax.set_ylabel("Ganancia o pérdida de poder adquisitivo tras el IRPF", fontsize=11, color=TINTA2)
    n = len(filas)
    n_antes = sum(f["categoria"].startswith("pérdida") for f in filas)
    n_conv = sum(f["categoria"].startswith("ganancia real convertida") for f in filas)
    n_gan = n - n_antes - n_conv
    ax.legend(handles=[Patch(color=TINTA2, label=f"La Letra ya pagaba menos que la inflación ({n_antes})"),
                       Patch(color=NARANJA, label=f"Pagaba algo más que la inflación, pero el IRPF la dejó en pérdida ({n_conv})"),
                       Patch(color=RAMPA[1], label=f"Le quedó algo de ganancia real tras el IRPF ({n_gan})")],
              loc="upper right", frameon=False, fontsize=10.5)
    h21 = next(v for d, v in hog if d.year == 2021 and d.month == 12)
    h23 = next(v for d, v in hog if d.year == 2023 and d.month == 12)
    ult = date.fromisoformat(filas[-1]["fecha_subasta"])
    fig.text(0.04, 0.955, f"Letras del Tesoro: en {n_antes + n_conv} de {n} subastas el ahorrador perdió poder adquisitivo tras pagar IRPF",
             fontsize=19, fontweight="bold", ha="left", va="top")
    fig.text(0.04, 0.9,
             f"Cada barra es una subasta de Letras a 12 meses, de mayo de 2022 (primer tipo positivo) a {MESL[ult.month - 1]} de {ult.year}. Mide cuánto\n"
             "ganó o perdió el ahorrador en poder adquisitivo al vencer la Letra, después de pagar el 19 % de IRPF sobre los intereses.\n"
             "Por debajo de cero, terminó pudiendo comprar menos que al empezar.",
             fontsize=11.5, color=TINTA2, ha="left", va="top", linespacing=1.5)
    pie(fig, "Fuente: Banco de España (tipo marginal de las subastas de Letras a 12 meses, cuadro ti_1_4) e INE (IPC, del mes de la subasta al mismo mes del año siguiente).\n"
             "Rentabilidad real = (1 + interés × 0,81) / (1 + inflación) − 1, con interés = tipo × 364/360. IRPF del 19 % (primer tramo del ahorro). Sin comisiones.\n"
             f"Datos y código: {REPO}")
    fig.savefig(SALIDA / "10_letras_tesoro_real.png")
    plt.close(fig)
    return n, n_antes, n_conv, h21, h23

if __name__ == "__main__":
    filas = tabla(); print(grafico(filas, hogares()))
