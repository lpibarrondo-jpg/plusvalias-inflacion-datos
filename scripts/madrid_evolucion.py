"""Gráfico 1 del artículo: valor de un piso medio de 80 m² en la ciudad de Madrid (2005-2026) frente al
precio de compra de 2007 actualizado con el IPC.
Fuentes: valor tasado de la vivienda libre por municipio (MIVAU, columna «Total», trimestral) e IPC (INE).

Uso: python scripts/madrid_evolucion.py
Salida: graficos/13_madrid_evolucion.png y data/processed/grafico13_madrid_evolucion.csv
"""
import csv, json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from graficos import plt, RAIZ, SALIDA, REPO, NARANJA, TINTA, TINTA2, MUTED, GRID, es, pie, IDX

M2 = 80
mv = json.load(open(RAIZ / "data" / "raw" / "mivau" / "valor_tasado_municipios.json", encoding="utf-8"))["Madrid"]
qs = sorted(mv)


def ipc_q(q):
    a, t = int(q[:4]), int(q[-1])
    return sum(IDX[f"{a}-{m:02d}"] for m in range(3 * t - 2, 3 * t + 1)) / 3


ipc07 = sum(IDX[f"2007-{m:02d}"] for m in range(1, 13)) / 12
compra = sum(mv[f"2007T{i}"] for i in range(1, 5)) / 4 * M2
xq = lambda q: int(q[:4]) + (int(q[-1]) - 1) / 4 + 0.125
casa = [(q, mv[q] * M2) for q in qs]
infl = [(q, compra * ipc_q(q) / ipc07) for q in qs if q >= "2007T1"]
minimo = min((t for t in casa if t[0] >= "2010T1"), key=lambda t: t[1])
ult, ult_i = casa[-1], infl[-1]
recupera = next(q for q, v in casa if q > "2010T1" and v >= compra)

with open(RAIZ / "data" / "processed" / "grafico13_madrid_evolucion.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["trimestre", "valor_piso_80m2", "compra_2007_actualizada_ipc"])
    d = dict(infl)
    for q, v in casa:
        w.writerow([q, round(v), round(d[q]) if q in d else ""])

fig, ax = plt.subplots(figsize=(12, 7.6), dpi=150)
fig.subplots_adjust(left=0.1, right=0.95, top=0.76, bottom=0.17)
ax.plot([xq(q) for q, _ in infl], [v for _, v in infl], color=NARANJA, lw=2.2, ls=(0, (5, 3)), zorder=3)
ax.plot([xq(q) for q, _ in casa], [v for _, v in casa], color=TINTA, lw=2.8, zorder=4)
for (q, v), c in [(("2007T3", compra), TINTA), (minimo, TINTA), (ult, TINTA), (ult_i, NARANJA)]:
    ax.scatter([xq(q)], [v], s=36, color=c, zorder=5)
ax.annotate(f"Compra 2007 (media del año): {es(compra)} €", (xq("2007T3"), compra), xytext=(2008.2, 378000),
            textcoords="data", ha="left", va="center", fontsize=11, fontweight="bold",
            arrowprops=dict(arrowstyle="-", color=MUTED, lw=1, shrinkB=5))
ax.annotate(f"{minimo[0][:4]}: {es(minimo[1])} €", (xq(minimo[0]), minimo[1]), xytext=(0, -24),
            textcoords="offset points", ha="center", fontsize=11, fontweight="bold")
ax.annotate(f"Valor en {ult[0][:4]} T{ult[0][-1]}: {es(ult[1])} €", (xq(ult[0]), ult[1]), xytext=(2023.3, 452000),
            textcoords="data", ha="right", va="center", fontsize=11, fontweight="bold",
            arrowprops=dict(arrowstyle="-", color=MUTED, lw=1, shrinkB=5))
ax.annotate(f"Precio de 2007 actualizado con el IPC: {es(ult_i[1])} €", (xq(ult_i[0]), ult_i[1]),
            xytext=(2026.1, 482000), textcoords="data", ha="right", va="center", fontsize=11,
            fontweight="bold", color=NARANJA)
ax.set_xlim(2005, 2026.9); ax.set_xticks(range(2005, 2027, 5)); ax.set_ylim(150000, 500000)
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{es(v / 1000)} mil €"))
ax.grid(axis="y", color=GRID, lw=1); ax.tick_params(length=0, labelsize=10.5)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
fig.text(0.04, 0.955, "Madrid: más del doble desde 2014, pero desde 2007 sube menos que los precios",
         fontsize=17.5, fontweight="bold", ha="left", va="top")
fig.text(0.04, 0.895,
         f"Piso medio de {M2} m² en la ciudad de Madrid. Desde el mínimo de {minimo[0][:4]}, +{es((ult[1] / minimo[1] - 1) * 100)} %. "
         f"Desde 2007, +{es((ult[1] / compra - 1) * 100)} %, frente a una inflación del {es((ult_i[1] / compra - 1) * 100)} %.\n"
         f"El valor no recupera la media de 2007 hasta {recupera[:4]} T{recupera[-1]}. Al final de la serie queda "
         f"{es(ult_i[1] - ult[1])} € (en euros de {ult[0][:4]}) por debajo del precio de 2007 actualizado.",
         fontsize=11.5, color=TINTA2, ha="left", va="top", linespacing=1.5)
pie(fig, f"Fuente: Ministerio de Vivienda y Agenda Urbana (valor tasado de la vivienda libre, municipio de Madrid, trimestral) e INE (IPC). Último dato: {ult[0][:4]} T{ult[0][-1]}.\n"
         "Valor de tasación medio, no precio de una vivienda concreta. El Índice de Precios de Vivienda del INE para la Comunidad de Madrid da también +41 % desde 2007.\n"
         f"Datos y código: {REPO}")
fig.savefig(SALIDA / "13_madrid_evolucion.png"); plt.close(fig)
print(es(compra), minimo, recupera, es(ult[1]), es(ult_i[1]))
