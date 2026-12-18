# Plusvalías nominales e inflación: datos y cálculos

Datos, scripts y metodología del artículo sobre cómo el IRPF grava como ganancia la parte del valor de un bien que solo es inflación.

El objetivo es que cualquier persona pueda comprobar cada cifra del artículo partiendo de fuentes oficiales.

## Fuentes

| Dato | Fuente | Serie / referencia | Estado |
| --- | --- | --- | --- |
| Índice de Precios de Consumo (IPC) | [INE](https://www.ine.es/dyngs/INEbase/operacion.htm?c=Estadistica_C&cid=1254736176802&idp=1254735976607) | IPC290751, «Nacional. Índice general. Índice», base 2025 | Descargado |
| Variación anual del IPC (verificación) | INE | IPC290750 | Descargado |
| Variación mensual del IPC desde 1961 (contexto y encadenado anterior a 2002) | INE | IPC290752 (`ine_ipc_variacion_mensual.csv`) | Descargado |
| Tipos de interés de depósitos de hogares | [Banco de España](https://www.bde.es/webbe/es/estadisticas/temas/tipos-interes.html), Boletín Estadístico | Cuadro 19.7 (nuevas operaciones, TEDR: DN_1TI1T0010, DN_1TI2T0024 a DN_1TI2T0027) y cuadro 19.10 (saldos vivos, DN_1TI1T0060) | Descargado |
| Ganancias patrimoniales declaradas en el IRPF | AEAT, Estadística de los declarantes del IRPF 2024, bloque V: [tabla nacional](https://sede.agenciatributaria.gob.es/AEAT/Contenidos_Comunes/La_Agencia_Tributaria/Estadisticas/Publicaciones/sites/irpf/2024/jrubikf530a7632efff77b3f64b82f5ebaacf18d5b28fc9.html) e [inmuebles](https://sede.agenciatributaria.gob.es/AEAT/Contenidos_Comunes/La_Agencia_Tributaria/Estadisticas/Publicaciones/sites/irpf/2024/jrubikf68b5114b8e5bc6fad9e56a670a6783c3409020da.html) | «Detalle de las operaciones de transmisión de activos por tipo de activo subyacente» (total, inmuebles, valores, resto) | Descargado |
| Periodo medio de posesión de viviendas transmitidas | [Colegio de Registradores, Anuario ERI 2024](https://www.registradores.org/documents/33383/148210/ERI%2BAnuario%2B2024.pdf), resumen ejecutivo, p. 7 | 17,7 años (2024) | Citado |
| Índice de Precios de Vivienda (IPV), por CCAA | [INE](https://www.ine.es/dyngs/INEbase/operacion.htm?c=Estadistica_C&cid=1254736152838&menu=resultados&idp=1254735976607) | Tabla 80271 (medias anuales, 2007-2025) y tabla 80270 (trimestral, hasta 2026 T2), base 2015, `data/raw/ine_ipv/` | Descargado |
| Valor tasado medio de la vivienda libre por municipio | [Ministerio de Vivienda y Agenda Urbana](https://apps.fomento.gob.es/boletinonline2/?nivel=2&orden=35000000), Estadística de Valor Tasado de Vivienda | Tabla 35103500 (municipios de más de 25.000 habitantes, trimestral desde 2005, €/m², columna Total), `data/raw/mivau/` | Descargado |
| IBEX 35, cierre de cada mes | [Banco de España, Boletín Estadístico, cuadro 22.25](https://www.bde.es/webbe/es/estadisticas/otras-clasificaciones/publicaciones/boletin-estadistico/capitulo-22.html) (fuente: Sociedad Rectora de la Bolsa de Madrid) | `be2225.csv`, columna IBEX-35 (base 29-12-1989 = 3.000), 1987-2026, `data/raw/bde/` | Descargado |
| Letras del Tesoro a 12 meses: tipo marginal de cada subasta | [Banco de España, estadísticas complementarias, cuadro ti_1_4](https://www.bde.es/webbe/es/estadisticas/compartido/datos/csv/ti_1_4.csv) | Serie diaria; solo días de subasta con dato, `data/raw/bde/` | Descargado |
| Letras del Tesoro por tenedores (hogares e ISFLSH) | [Banco de España, Boletín Estadístico, cuadro 22.3](https://www.bde.es/webbe/es/estadisticas/compartido/datos/csv/be2203.csv) | Cartera firme, valor facial, mensual, `data/raw/bde/` | Descargado |
| Intereses declarados y cuota del ahorro, IRPF 2019-2024 | AEAT, Estadística de los declarantes del IRPF, partidas 027, 030, 510, 540 y 541, total nacional (enlace de cada tabla en el CSV) | `data/raw/aeat_irpf_2019_2024_intereses_y_cuota_ahorro.csv` | Descargado |
| Intereses declarados por tramo de renta, IRPF 2024 | AEAT, Estadística de los declarantes del IRPF 2024, partidas 027 y 030 por tramos de rendimientos e imputaciones, total nacional | `data/raw/aeat_irpf2024_intereses_por_tramos_renta.csv` | Descargado |
| Compraventas de viviendas | INE, Estadística de Transmisiones de Derechos de la Propiedad (ETDP) | ETDP1826, «Total Nacional. General. Compraventa. Número», mensual, `data/raw/ine_etdp/` | Descargado |
| Coeficientes de actualización del IRPF de Álava (2026) | [Decreto Foral 41/2025](https://www.araba.eus/botha/Boletines/2025/146/2025_146_03735_C.pdf), BOTHA n.º 146, 26-12-2025, art. 1 (art. 45.2 de la Norma Foral 33/2013) | 2007: 1,489; 2008: 1,430 | Citado |
| Escala del ahorro del IRPF | [BOE](https://www.boe.es/buscar/act.php?id=BOE-A-2006-20764), Ley 35/2006, arts. 66 y 76, todas sus versiones (API de legislación consolidada) | `data/raw/boe/lirpf_a66.xml`, `lirpf_a76.xml` | Descargado |

## Calculadora

`calculadora/index.html` es una página autónoma: cada persona introduce la fecha y el precio de compra y de venta de su vivienda (y, si quiere, los gastos) y ve qué parte de la ganancia es inflación, la ganancia real y el IRPF con la ley actual frente al que pagaría si se descontara la inflación. Aplica la escala del ahorro de 2026, como si esa ganancia fuera la única renta del ahorro del año, sin coeficientes de abatimiento.

- Fechas: un mes concreto, un trimestre (media de sus tres meses) o «Todo el año» (media de los doce). Con «Todo el año» 2007 en la compra y «Abr-jun» 2026 en la venta reproduce exactamente el caso de Madrid del artículo (pérdida real de 19.083 €, IRPF de 27.832 €); con «Todo el año» 2002 y septiembre de 2026, el del gráfico 12 (6.948 €, 1 € menos que el artículo porque el precio de venta se introduce redondeado).
- Exenciones: calcula la de mayores de 65 (art. 33.4.b LIRPF) y la de reinversión en vivienda habitual, proporcional y con el préstamo pendiente restado del importe obtenido (art. 38.1 LIRPF y 41.1 RIRPF). No comprueba los requisitos. Reproduce los 6.070 €, 3.776 €, 3.429 € y 0 € de la tabla del artículo.

- Se genera con `python scripts/construir_calculadora.py`, que incrusta el IPC mensual del INE en la página a partir de `calculadora/plantilla.html`.
- Desde enero de 2002 usa el índice oficial; antes lo reconstruye hacia atrás con la variación mensual oficial redondeada a un decimal, y la página avisa de que el resultado es aproximado.
- Su lógica se comprobó contra un cálculo independiente en Python en cinco casos, incluido el del gráfico 4 (32.448 € de IRPF).

## Jurisprudencia

La STC 67/2023 es la única sobre el IRPF y **desestimó** la cuestión: avaló que el impuesto no actualice con la inflación el valor de compra de los inmuebles. Las de la plusvalía municipal fueron favorables al contribuyente y se citan por contraste.

| Sentencia | Sentido del fallo | Enlace | Copia local |
| --- | --- | --- | --- |
| STC 67/2023, de 6 de junio (IRPF, coeficientes de actualización de inmuebles) | Desestima: es constitucional no corregir la inflación. Voto particular de dos magistrados | [TC](https://hj.tribunalconstitucional.es/es/Resolucion/Show/29515) · [BOE](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2023-16398) | `data/raw/sentencias/BOE-A-2023-16398.xml` |
| STC 221/1992, de 11 de diciembre (plusvalía municipal) | Desestima: avala el principio nominalista salvo inflación «extrema» | [TC](https://hj.tribunalconstitucional.es/es/Resolucion/Show/2108) · [BOE](https://www.boe.es/diario_boe/txt.php?id=BOE-T-1993-1242) | `data/raw/sentencias/BOE-T-1993-1242.xml` |
| STC 26/2017, de 16 de febrero (plusvalía municipal, Gipuzkoa) | Estima en parte: nula si grava incrementos inexistentes | [TC](https://hj.tribunalconstitucional.es/es/Resolucion/Show/25265) · [BOE](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2017-3255) | `data/raw/sentencias/BOE-A-2017-3255.xml` |
| STC 59/2017, de 11 de mayo (plusvalía municipal) | Estima en parte: nula si grava incrementos inexistentes | [TC](https://hj.tribunalconstitucional.es/es/Resolucion/Show/25349) · [BOE](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2017-6855) | `data/raw/sentencias/BOE-A-2017-6855.xml` |
| STC 126/2019, de 31 de octubre (plusvalía municipal) | Estima: inconstitucional cuando la cuota supera la ganancia | [TC](https://hj.tribunalconstitucional.es/es/Resolucion/Show/26072) · [BOE](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2019-17639) | `data/raw/sentencias/BOE-A-2019-17639.xml` |
| STC 182/2021, de 26 de octubre (plusvalía municipal) | Estima: anula el método de cálculo de la base | [TC](https://hj.tribunalconstitucional.es/es/Resolucion/Show/26840) · [BOE](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2021-19511) | `data/raw/sentencias/BOE-A-2021-19511.xml` |

## Estructura

```
data/raw/         Datos tal como los publica la fuente, sin modificar
data/processed/   Tablas derivadas (Excel con fórmulas y tablas de cada gráfico)
graficos/         Gráficos del artículo (PNG)
calculadora/      Calculadora interactiva (index.html generado y su plantilla)
scripts/          Scripts de descarga, cálculo y gráficos
```

## Cómo reproducirlo

Requisitos: Python 3.10 o superior y `openpyxl`.

```bash
python scripts/descargar_ipc.py        # descarga el IPC y su variación mensual desde la API del INE
python scripts/construir_hoja_ipc.py   # genera data/processed/IPC_Espana_base_INE.xlsx
python scripts/graficos.py             # genera graficos/ y sus tablas en data/processed/
python scripts/vender_con_perdidas.py  # gráfico 6: comprar en 2007-2008 y vender hoy, por CCAA
python scripts/reinversion.py          # gráfico 7: escenarios con la exención por reinversión
python scripts/ciudades.py             # gráfico 8: grandes ciudades (requiere xlrd)
python scripts/acciones.py             # gráfico 9: IBEX 35 por año de compra
python scripts/letras.py               # gráfico 10: Letras del Tesoro a 12 meses
python scripts/intereses_agregado.py   # gráfico 11: intereses declarados e IRPF frente a la inflación
python scripts/quien_paga.py           # gráfico 12: intereses declarados por tramo de renta (2024)
```

Requiere además `matplotlib` y `numpy` para los gráficos, y la fuente Inter para que los textos queden como en los PNG publicados. Con el Python de python.org en macOS, instala `certifi` (`pip install certifi`) para que la descarga del INE no falle por certificados.

Abre el Excel en Excel o LibreOffice para que se calculen las fórmulas. En la hoja, el texto azul es dato de la fuente y el negro es fórmula.

## Verificación

- La suma de los 297 índices mensuales (enero 2002 – septiembre 2026) es 23.424,447, idéntica a la que devuelve la API del INE.
- Las 285 tasas interanuales recalculadas a partir del índice coinciden con las publicadas por el INE (serie IPC290750), con una tolerancia de 0,1 puntos por el redondeo de la publicación.

## Gráficos

### Equivalencia con la numeración del artículo

Los scripts y archivos conservan su numeración interna, que es anterior a la versión final del artículo:

| Artículo | Archivo | Script |
| --- | --- | --- |
| Gráfico 1 | `13_madrid_evolucion.png` | `madrid_evolucion.py` |
| Gráfico 2 | `08_ciudades_irpf_sobre_ganancia_real.png` | `ciudades.py` |
| Gráfico 3 | `01_poder_adquisitivo_1000eur.png` | `graficos.py` |
| Gráfico 4 | `06_compra_2007_vende_hoy.png` | `vender_con_perdidas.py` |
| Gráfico 5 | `07_reinversion_vivienda_habitual.png` | `reinversion.py` |
| Gráfico 6 | `09_ibex_inflacion_por_anio_compra.png` | `acciones.py` |
| Gráfico 7 | `10_letras_tesoro_real.png` | `letras.py` |
| Gráfico 8 | `03_depositos_rentabilidad_real.png` | `graficos.py` |
| Gráfico 9 | `11_intereses_irpf_inflacion.png` | `intereses_agregado.py` |
| Gráfico 10 | `05_inflacion_en_plusvalias_inmuebles_2024.png` | `graficos.py` |
| Gráfico 11 | `12_quien_paga_intereses_por_renta.png` | `quien_paga.py` |
| Gráfico 12 | `04_que_arregla_cada_medida.png` | `graficos.py` |

No se usan en el artículo: `02_tipo_efectivo_ganancia_real.png` y `06_compra_2008_vende_hoy.png`.

### Archivos

| Gráfico | Qué muestra | Tabla de datos |
| --- | --- | --- |
| `01_poder_adquisitivo_1000eur.png` | Valor real hoy de 1.000 € guardados sin invertir desde enero de 2002 | `grafico1_poder_adquisitivo_1000eur.csv` |
| `02_tipo_efectivo_ganancia_real.png` | Cuota del IRPF dividida entre la ganancia real, por año de compra y rentabilidad real anual | `grafico2_tipo_efectivo_real.csv` |
| `03_depositos_rentabilidad_real.png` | Rentabilidad real anual de un depósito a plazo de hasta 1 año, antes y después del IRPF | `grafico3_depositos_real.csv` |
| `04_que_arregla_cada_medida.png` | IRPF del caso de 2002 con la ley vigente, con la escala actualizada y descontando la inflación de la ganancia | `tabla_escala_ahorro_actualizada.csv` |
| `05_inflacion_en_plusvalias_inmuebles_2024.png` | Parte de las plusvalías inmobiliarias declaradas en 2024 que solo compensa la inflación, según años de tenencia | `grafico5_inflacion_plusvalias_inmuebles_2024.csv` |
| `06_compra_2007_vende_hoy.png` (y `06_compra_2008_vende_hoy.png`) | Variación del precio de la vivienda en euros y descontada la inflación desde la media de 2007 (o 2008) hasta el último trimestre, por CCAA, y ejemplo de IRPF frente a Álava | `grafico6_compra_2007_venta_hoy.csv`, `grafico6_ejemplo_compra_2007.csv` (y los de 2008) |
| `07_reinversion_vivienda_habitual.png` | IRPF de la venta de 2007 según se reinvierta todo, parte o nada en otra vivienda habitual, frente a un comprador de 2013 | `grafico7_reinversion.csv` |
| `08_ciudades_irpf_sobre_ganancia_real.png` | IRPF dividido entre la ganancia real al vender hoy un piso de 80 m² en 15 ciudades, por año de compra | `grafico8_ciudades.csv` |
| `09_ibex_inflacion_por_anio_compra.png` | 50.000 € invertidos en el IBEX 35 cada año de 1995 a 2024 y vendidos en septiembre de 2026: parte de la ganancia que es inflación e IRPF sobre la ganancia real | `grafico9_ibex_por_anio_compra.csv` |
| `10_letras_tesoro_real.png` | Letras a 12 meses subastadas de mayo de 2022 a septiembre de 2025: tipo, tipo tras IRPF e inflación durante su vida; Letras en manos de hogares | `grafico10_letras_12m.csv` |
| `11_intereses_irpf_inflacion.png` | Intereses y Letras declarados en el IRPF 2019-2024, IRPF estimado al 19 % y tipo medio de los depósitos a plazo frente al IPC | `grafico11_intereses_irpf_inflacion.csv` |
| `12_quien_paga_intereses_por_renta.png` | Declaraciones con intereses en 2024 por tramo de renta, interés medio e IRPF al 19 % | `grafico12_intereses_por_tramo_renta_2024.csv` |
| `13_madrid_evolucion.png` | Valor de un piso medio de 80 m² en la ciudad de Madrid (2005-2026) frente al precio de compra de 2007 actualizado con el IPC | `grafico13_madrid_evolucion.csv` |

### Supuestos del gráfico 13

Valor tasado medio de la ciudad de Madrid (MIVAU, columna «Total», trimestral) × 80 m², frente al precio de compra de 2007 (media de sus cuatro trimestres: 307.594 €) actualizado con el IPC trimestral. Mínimo en 2014 T3 (189.760 €); el valor no recupera la media de 2007 hasta 2023 T4; último dato, 2026 T2 (433.472 €: +128 % desde el mínimo y +41 % desde 2007, frente a una inflación del 47,1 %). Contraste: el IPV del INE para la Comunidad de Madrid da +40,8 % de 2007 a 2026 T2.

### Supuestos del gráfico 2

- Bien comprado por 150.000 € a mitad del año indicado y vendido en el último mes con IPC definitivo.
- Precio de venta = precio de compra × coeficiente IPC × (1 + rentabilidad real anual) ^ años de tenencia.
- Coeficiente IPC = índice del último mes / índice medio del año de compra.
- Cuota = escala del ahorro del IRPF 2026 (19 %, 21 %, 23 %, 27 % y 30 %; tramos de 6.000, 50.000, 200.000 y 300.000 €) aplicada a la ganancia nominal.
- Tipo efectivo real = cuota / (precio de venta − precio de compra × coeficiente IPC).
- Sin gastos de compraventa, exenciones (vivienda habitual de mayores de 65, reinversión), reducciones ni compensación con pérdidas.

### Supuestos del gráfico 3

- Tipo del depósito: media anual del TEDR de nuevas operaciones de depósitos a plazo de hogares hasta 1 año (Banco de España, cuadro 19.7, columna 3).
- Inflación: variación de la media anual del IPC respecto a la del año anterior.
- Rentabilidad real antes del IRPF = (1 + tipo) / (1 + inflación) − 1.
- Rentabilidad real después del IRPF = (1 + tipo × (1 − 0,19)) / (1 + inflación) − 1, con el 19 % del primer tramo de la base del ahorro.
- Lectura correcta del recuento: en 13 de los 23 años el depósito ya perdía poder adquisitivo antes de impuestos; el IRPF añadió 3 (2008, 2012 y 2013) y agravó la pérdida en el resto.
- **Convención temporal.** Se compara el tipo de cada año con la inflación de ese mismo año. Como un depósito a un año vence al siguiente, el CSV incluye también la comparación con la inflación del año siguiente (columnas `_desfasado`): salen 14 años negativos antes del IRPF y 15 después, de 22 con datos. El mensaje no cambia, pero sí años concretos: 2022 pasa de −7,6 % a −3,3 % y el peor año pasa a ser 2021 (−7,7 %).
- **Tipo del IRPF.** Se usa el 19 % en todos los años por sencillez. Los tipos reales fueron otros: escala general hasta 2006, 18 % en 2007-2009, 21 % o más en 2012-2014 y 19,5 % en 2015. Con el tipo mínimo de cada año siguen saliendo 16 años negativos.

### Escala del ahorro y gráfico 4

Umbrales de la escala del ahorro según las versiones de los arts. 66 y 76 LIRPF publicadas por el BOE, actualizados con el IPC desde la media del año en que entraron en vigor:

| Umbral legal | Vigente desde | Norma | Umbral actualizado |
| --- | --- | --- | --- |
| 6.000 € | 2010 | Ley 26/2009 | 8.505 € |
| 50.000 € | 2015 | Ley 26/2014 | 66.539 € |
| 200.000 € | 2021 | Ley 11/2020 | 248.620 € |
| 300.000 € | 2023 | Ley 31/2022 | 332.323 € |

Los importes actualizados se recalculan con cada nueva descarga del IPC.

El gráfico 4 usa el caso de 2002 con un 0,5 % de rentabilidad real anual, un escenario de rentabilidad baja. Con un 2 % (venta por 423.615 €), el IRPF sería de 64.756 € con la ley vigente, 62.430 € actualizando la escala y 35.986 € descontando la inflación de la ganancia: la conclusión se mantiene.

### Supuestos del gráfico 5

- Base: operaciones con inmuebles con ganancia y sin beneficio fiscal (sin exenciones ni reducciones) del IRPF 2024: valor de adquisición 27.400 M€ y ganancia 13.178 M€ (AEAT). Es el resultado positivo declarado; la parte imputable a 2024 es 12.936 M€ (un 1,8 % menos), porque algunas ganancias se imputan a otros ejercicios.
- Componente de inflación = valor de adquisición × (IPC medio de 2024 / IPC del mes medio de compra − 1). El mes medio de compra es mediados de 2024 menos los años de tenencia.
- Tenencia central: 17,7 años, periodo medio de posesión de las viviendas transmitidas en 2024 según el Colegio de Registradores. Como la estadística de la AEAT incluye inmuebles que no son vivienda, se muestran también 10 y 15 años.
- **Sensibilidad a la tenencia** (`grafico5_sensibilidad_tenencia.csv`). Con la distribución de los Registradores (9,64 % de 0 a 2 años, 10,43 % de 2 a 5, 12,76 % de 5 a 10 y 67,17 % de más de 10, con la cola uniforme hasta 38,5 años para que la media sea 17,7), el factor de inflación sobre el valor de compra es 0,42 con la media, 0,63 ponderando por número de ventas y 0,48 ponderando por un valor de compra proporcional al IPC. La media, por tanto, probablemente infravalora el componente de inflación. Podría ocurrir lo contrario si se pondera por precios de vivienda, que subieron más que el IPC entre 1997 y 2007. El IPC anterior a 2002 se encadena con la variación mensual oficial, redondeada a un decimal.
- El titular da un rango (del 48 % con 10 años al 87 % con 17,7) porque el resultado depende de la tenencia, que la AEAT no publica.
- IRPF atribuible: componente de inflación × 21 % (rango 19-23 %, los tramos en que se integra la mayoría de estas ganancias). Es una estimación de lo que se habría gravado sobre esa parte, no una recaudación medida: no descuenta las pérdidas de inmuebles que se compensan en la base del ahorro (5.110 M€ imputables a 2024).
- No se estiman valores (acciones y fondos) por falta de datos públicos sobre su periodo de tenencia. Tampoco se ajustan las operaciones con pérdidas, cuyas pérdidas reales también serían mayores.
- Solo aparecen las ventas realizadas: quien acumula grandes plusvalías tiende a no vender para no tributar (efecto bloqueo), así que estas cifras no recogen las ganancias latentes.

### Supuestos del gráfico 6

- Precio: IPV del INE, índice general (vivienda nueva y de segunda mano). Compra = media anual de 2007 (o 2008); venta = último trimestre publicado (2026 T2). Inflación = IPC medio del trimestre de venta / IPC medio del año de compra (+47,1 % desde 2007; +41,4 % desde 2008).
- El IPV mide precios medios a calidad constante. No dice qué le pasó a cada vivienda concreta: el gráfico describe la vivienda media de cada territorio, no a cada vendedor.
- Categorías: «Paga IRPF y pierde» = la variación nominal es positiva (hay ganancia sujeta en el IRPF de territorio común) y la real es negativa. País Vasco y Navarra tienen IRPF foral y se muestran aparte: los territorios vascos actualizan el valor de adquisición con coeficientes (Álava: 1,489 para compras de 2007 vendidas en 2026). En Navarra el precio medio ni siquiera sube en euros.
- Ejemplo: vivienda de 200.000 € comprada en 2007 que evoluciona como el IPV nacional (+33,6 %): venta por 267.200 €, ganancia nominal de 67.200 €, IRPF de 14.336 € con la escala del ahorro de 2026 y pérdida real de 27.055 €. Con gastos (10 % al comprar, 3 % al vender): ganancia de 39.184 €, IRPF de 8.109 € y pérdida real de 64.497 €. En Álava el valor de adquisición actualizado (297.800 € sin gastos) supera al de venta: hay pérdida y no hay cuota.
- No se aplican las exenciones por reinversión en vivienda habitual (art. 38 LIRPF) ni por transmisión de la vivienda habitual por mayores de 65 años (art. 33.4.b LIRPF): quien se acoge a ellas no tributa. El caso afecta sobre todo a segundas viviendas, inmuebles de inversión y viviendas habituales vendidas sin reinvertir (por ejemplo, para pasar a vivir de alquiler) por menores de 65 años.
- Compraventas: el INE registró 775.300 compraventas de vivienda en 2007 y 552.080 en 2008 (ETDP, fecha de inscripción registral). No todas siguen en manos del mismo propietario ni todas se venderán con ganancia nominal: es la dimensión de la cohorte, no el número de afectados.

### Supuestos del gráfico 7

- Misma operación que el ejemplo del gráfico 6 (200.000 € en 2007, venta por 267.200 €, sin gastos), vendedor menor de 65 años salvo donde se indica.
- Exención por reinversión (art. 38.1 LIRPF y art. 41.1 RIRPF, textos en `data/raw/boe/`): si se reinvierte menos de lo obtenido, solo se exime la parte proporcional de la ganancia. Si la vivienda vendida se compró con préstamo, el importe obtenido es el valor de transmisión menos el principal pendiente. La nueva vivienda puede pagarse con hipoteca: cuenta su precio total.
- Mayores de 65 que venden su vivienda habitual: exentos (art. 33.4.b LIRPF), reinviertan o no.
- La ley no prevé reducir el valor de adquisición de la nueva vivienda en la ganancia exenta: la exención es definitiva, no un aplazamiento (lectura del art. 35.1 LIRPF y del art. 41 RIRPF).
- Contraste: la misma vivienda media comprada en 2013 (+107,6 % nominal, +59,8 % real) y reinvertida en una más cara no paga nada sobre 155.434 € de ganancia real.

### Supuestos del gráfico 8

- Precio de compra = valor tasado medio de la vivienda libre del municipio (media de los cuatro trimestres del año de compra) × 80 m². Precio de venta = valor del último trimestre publicado (2026 T2) × 80 m². Fuente: Ministerio de Vivienda y Agenda Urbana, tabla 35103500. Desde 2010 la tabla separa viviendas de hasta 5 años y de más de 5; se usa siempre la columna Total.
- Es valor de tasación, no precio de compraventa, y es la media de cada ciudad: cambia con la mezcla de viviendas tasadas cada trimestre y no sigue a una vivienda concreta.
- Inflación: IPC medio del trimestre de venta / IPC medio del año de compra. IRPF: escala del ahorro de 2026 de territorio común, sin gastos ni exenciones.
- Se excluyen las capitales vascas y Pamplona por su IRPF foral. Córdoba no aparece porque su serie está partida en el archivo original (provincia escrita de dos formas).
- Sensibilidad: las casillas con poca ganancia real cambian mucho según el trimestre. Barcelona, compra en 2019: el IRPF se lleva el 78 % de la ganancia real vendiendo en 2026 T2, el 58 % vendiendo en 2026 T1 y entre el 69 % y el 84 % según el trimestre de compra de 2019 (la serie es estable, con entre 3.300 y 5.700 tasaciones por trimestre; sube un 35 % en euros frente a un 25,5 % de inflación). Palma, compra en 2007: ganancia real de 1.265 € en 2026 T2, de 4.025 € en 2026 T1 y pérdida real de 11.582 € en 2025 T4; en los tres casos el IRPF (17.000-21.600 €) recae casi entero sobre inflación.
- Contraste: con el Índice de Precios de Vivienda del INE (por comunidad autónoma), un piso de la Comunidad de Madrid comprado en 2007 sube un 40,8 % en euros, también por debajo de la inflación (47,1 %).

### Supuestos del gráfico 9

- IBEX 35 a fin de mes (Banco de España, cuadro 22.25). Es un índice de precios: no incluye dividendos, que tributan cada año como rendimientos del capital mobiliario. Para la ganancia patrimonial al vender solo cuenta el precio.
- Cada año de compra: 50.000 € en 12 aportaciones iguales a fin de cada mes de ese año, no una compra en el máximo. Venta al cierre de septiembre de 2026 (19.426,2 puntos).
- IPC: INE. Antes de 2002, encadenado hacia atrás con la variación mensual oficial (IPC290752), redondeada a un decimal: aproximado.
- Sin comisiones, gastos ni compensación con otras pérdidas. Se excluyen compras anteriores a 1995 porque tienen régimen transitorio (DT 9ª LIRPF, abatimiento).
- Resultado: el IRPF supera toda la ganancia real, o se paga con pérdida real, para compras en 1998, 1999, 2000, 2006 y 2007; se lleva más de la mitad en 2001, 2005 y 2008. En el resto oscila entre el 23 % y el 42 %.

### Supuestos del gráfico 10

- Tipo marginal de cada subasta de Letras a 12 meses (Banco de España). El tipo medio, que es el que obtiene la mayoría de inversores, difiere en milésimas. Rendimiento = tipo × 364/360.
- Inflación de cada letra: IPC del mes de la subasta frente al mismo mes del año siguiente. Por eso la serie acaba en la subasta de septiembre de 2025.
- IRPF del 19 %, primer tramo de la base del ahorro (lo habitual para un ahorrador medio). Con tipos mayores el resultado empeora.
- Desde mayo de 2022 (primera subasta a 12 meses con tipo positivo) hay 41 subastas: en 23 la letra pagó menos que la inflación y aun así tributó, y en 8 el IRPF convirtió una ganancia real pequeña en pérdida. Solo en 10 queda ganancia real después del impuesto.
- Letras en manos de hogares e ISFLSH: 17 millones de euros en diciembre de 2021 y 24.428 millones en diciembre de 2023 (valor facial). El script las calcula para el texto, pero desde la revisión de diciembre de 2026 ya no las dibuja: el gráfico es una barra por subasta con la ganancia o pérdida real tras el IRPF, (1 + interés × 0,81) / (1 + inflación) − 1.

### Supuestos del gráfico 11

- Intereses: partidas 027 (intereses de cuentas, depósitos y activos financieros en general) y 030 (Letras del Tesoro) de la Estadística de los declarantes del IRPF, total nacional del territorio de régimen común. El saldo negativo de la partida 030 en 2022 (-14.005 €) se toma como cero.
- IRPF estimado al 19 %, el tipo más bajo de la base del ahorro: es una cota inferior. El tipo medio efectivo de toda la base del ahorro fue del 21-22 % (cuota íntegra del ahorro / base liquidable del ahorro). No incluye las retenciones del 19 % soportadas por quienes no presentan declaración.
- Comparación con la inflación: tipo medio de los depósitos a plazo de los hogares (saldos vivos, Banco de España) frente al IPC medio anual. Es una referencia agregada: no todos los intereses vienen de depósitos y algunas Letras sí batieron a la inflación (gráfico 10). Lo que se afirma es que, de media, el ahorro que paga intereses no ganó a la inflación en 2019 ni de 2021 a 2024.
- Resultado: de 2021 a 2024, 11.591 millones de euros de intereses y Letras declarados y al menos 2.202 millones de IRPF, en años en que el depósito a plazo medio perdió frente a la inflación. No se afirma que cada euro de esos intereses perdiera: parte de las Letras de 2023 sí ganaron a la inflación (gráfico 10) y en rentas bajas el mínimo personal puede reducir la cuota.

### Supuestos del gráfico 12

- Unidad: declaraciones (liquidaciones) con importe en la partida 027, no personas. Una declaración conjunta puede incluir a varias personas.
- Tramo: rendimientos e imputaciones totales del declarante, según la AEAT. El tramo «negativo y cero» se suma al primero.
- IRPF al 19 % solo como referencia. Por debajo de 12.000 € de renta, el mínimo personal (5.550 €, más para mayores de 65 y 75 años) puede no quedar absorbido por la base general y reducir o anular la cuota del ahorro: por eso esos tramos se marcan aparte y no se les atribuye cuota.
- Resultado: 6.794.229 declaraciones con intereses; 3.719.116 (55 %) de rentas de 30.000 € o menos, con 1.540 millones de euros de intereses (26,5 % del total). En el tramo de 12.000 a 30.000 €: 2.062.034 declaraciones, 968 millones de intereses y al menos 184 millones de IRPF.

### Verificación de la AEAT

La suma de las 99 cifras de importe (el fichero tiene 115 filas; 16 son recuentos de operaciones) del fichero `aeat_irpf2024_transmisiones_por_activo.csv` (1.322.549.047.380 €) coincide con la de las tablas publicadas, y la suma de los resultados por tipo de activo coincide con el total publicado.

## Verificación del Banco de España

Los 285 meses (enero 2003 – septiembre 2026) de las seis series del fichero `bde_tipos_depositos_hogares_mensual.csv` se comprobaron frente al CSV oficial del Banco de España (`be1907.csv` y `be1910.csv`), primero por sumas de columna y después mes a mes: coinciden.

## Auditoría

Antes de publicar, el repositorio pasó una auditoría independiente en solo lectura (Gemini y otra sesión de Claude), con el encargo de `AUDITORIA_GEMINI.md`. No encontró errores críticos. Sus correcciones (titular del gráfico 5 en rango, recuento del gráfico 3, sentido del fallo de la STC 67/2023, «habría gravado» en lugar de «cobró», enlaces de la AEAT y los hallazgos menores) están incorporadas.

Segunda ronda (23-11-2026, gráficos 6 a 12 y calculadora): informe completo en `auditorias/2026-11-23_gemini_segunda_ronda.md`. Sin errores críticos; verificó a mano las cifras principales de cada gráfico. Correcciones incorporadas: titular del gráfico 11 («en años en que el depósito medio perdió frente a la inflación»), redondeo del tipo de 2023 en ese gráfico (1,11 %), dato del 26,5 % del importe en el gráfico 12 y nota sobre el uso del IPC de 1961-2001. Limitaciones que el propio informe declara: no ejecutó los scripts ni redescargó las fuentes; revisó la coherencia interna sobre extractos.

Revisiones del borrador del artículo (24-11-2026): `auditorias/2026-11-24_revision_borrador_1.md` y `auditorias/2026-11-24_revision_borrador_2.pdf`. Correcciones incorporadas en el repositorio: la pérdida real de quien invirtió en el IBEX en 2007 es del 13 % de su poder adquisitivo (antes se expresaba, mal, como 19 %: eran 9.598 € de pérdida real por cada 50.000 € nominales invertidos) y el pie del gráfico 4 ya no remite al gráfico 2.

Revisión del 10-12-2026 (Muse): `auditorias/2026-12-10_revision_muse.md`. Recalculó las cifras principales y todas cuadran. Cambios incorporados:

- Las pérdidas y ganancias reales se declaran en euros de la fecha de venta (artículo y pies de los gráficos 2, 4 y 5).
- Fecha de corte explícita en el artículo («datos hasta septiembre de 2026; vivienda, 2.º trimestre de 2026»).
- Gráfico 10 (plusvalías de 2024) presentado como estimación: cada barra supone una misma tenencia para todas las ventas y no descuenta pérdidas compensables.
- Gráfico 2 (ciudades): leyenda de las casillas sin ganancia en euros, nota sobre Palma 2007 y, en el texto, picos del 65-93 % y 10 de 15 ciudades para compras de 2010.
- Gráfico 5 (reinversión): mismo orden que la tabla del artículo, que ahora incluye el caso con hipoteca pendiente y el de mayores de 65.
- Gráfico 9 (intereses): 2019 y 2020 marcados como referencia fuera del total; IRPF por año con un decimal para que la suma dé 2.202,3 M€ (antes, al sumar las cifras redondeadas salía 2.203).
- Gráfico 7 (Letras): rehecho como una barra por subasta, legible en móvil.
- Gráfico 4: aclara que en Álava la cuota es cero porque, con el coeficiente foral, la ganancia sale negativa. Gráfico 6: «sin dividendos» en el subtítulo.
- Artículo: aclaración de las dos series de depósitos (operaciones nuevas en el gráfico 8, saldos vivos en el 9), cita literal y contexto de la STC 27/1981 (FJ 6) y de la STC 221/1992 (FJ 5 y 6), plusvalía municipal, coeficientes de abatimiento, glosario, resumen inicial y «mecanismo» en lugar de «trampa».
- Calculadora: periodos (año y trimestre) y exenciones, como se explica en su sección.
- No se adoptó el cambio de 2.202 a 2.203 M€: 11.591 × 19 % = 2.202,3; la diferencia venía del redondeo de las etiquetas.

Auditoría del 18-12-2026 (fiscal, calculadora y gráficos): `auditorias/2026-12-18_auditoria_fiscal_calculadora_graficos.md`. Recalculó los ejemplos y probó la calculadora en vivo; no encontró errores que invaliden las cifras. Cambios incorporados:

- Los 2.202 M€ de IRPF por intereses se presentan como estimación al 19 % («unos 2.200 millones»), no como cota inferior: el mínimo personal y familiar y la compensación de pérdidas pueden rebajar la cuota de algunos ahorradores, y los tramos del 21-23 % y los no declarantes la elevan (artículo y gráficos 9 y 11).
- Supuestos junto a los titulares: vivienda con valores medios de tasación y sin exenciones; bolsa con el IBEX sin dividendos. La metodología indica que los tipos suponen que la ganancia es la única renta del ahorro y que el mínimo personal está cubierto por otras rentas, y que no se incluyen mejoras ni amortizaciones.
- Matices: el abatimiento solo reduce la ganancia generada hasta el 19-1-2006; el IRPF aplicable depende de la residencia del vendedor (Álava); los 17 territorios de régimen común incluyen Ceuta y Melilla; la objeción de la hipoteca queda como discutible; el ejemplo de la pensionista aclara que −215 € es la cuenta en euros de final de año (−210 € en euros de principios de año).
- Calculadora: el sello ya no mezcla numeradores (ahora «X € de tu IRPF (Y %) se debe a la inflación»); el resultado se atenúa y no se puede copiar si los datos dejan de ser válidos; el ejemplo por defecto se rotula como ejemplo; avisos junto al resultado (abatimiento si la compra es anterior a 1995, régimen foral, mejoras y amortizaciones); el campo de reinversión pide el precio total de la nueva vivienda aunque se financie, con los requisitos de plazo; «toda es inflación, y más» cuando la inflación supera la ganancia; frase correcta para ventas exentas; desplegables sin cortes.
- Gráficos: el texto secundario se agranda un 18 % para el móvil (`ESCALA_TEXTO` en `graficos.py`, con reajuste automático de líneas y ejes); el mapa de calor de las 15 ciudades muestra una sola cifra por casilla; el gráfico de los 1.000 € arranca el eje en cero; en el artículo, cada gráfico se abre a tamaño completo.
- No adoptado: el 50 % de inclusión de las plusvalías en Portugal (tangencial al argumento) y la diferencia de 1 € entre 82.114 y 82.115 € (redondeo de los gastos en la calculadora).

## Notas de metodología

- **Cambio de base.** Desde enero de 2026 el INE publica el IPC en base 2025. Es un cambio de escala: las tasas de variación no cambian respecto a bases anteriores.
- **Periodo.** El índice exacto empieza en enero de 2002. Para 1961–2001 el INE solo ofrece variaciones mensuales redondeadas a un decimal (IPC290752). Se usan, encadenadas hacia atrás desde enero de 2002 y por tanto de forma aproximada, en la sensibilidad del gráfico 5, en las compras de 1995 a 2001 del gráfico 9 y en la calculadora para fechas anteriores a 2002.
- **Comparaciones.** Para un año completo se usa el índice medio anual; para una fecha concreta, el índice del mes.
- **Último dato.** Septiembre de 2026 (definitivo). Octubre de 2026 solo tiene dato adelantado y no se usa en ningún cálculo, aunque aparece en los ficheros de variación descargados para verificación (`ine_IPC290750_variacion_anual_2003plus.txt` e `ine_ipc_variacion_mensual.csv`).

Última actualización de datos: 9 de noviembre de 2026.
