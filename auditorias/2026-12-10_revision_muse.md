# Revisión — El impuesto invisible: Hacienda cobra por la parte de tu ganancia que no existe
Luis · 24 nov 2026 · 16 páginas · PDF revisado página a página (texto + gráficos renderizados)
Repo comprobado: github.com/lpibarrondo-jpg/plusvalias-inflacion-datos — público, 21 commits, con `data/`, `scripts/`, `graficos/`, `calculadora/` y `auditorias/`.

## Veredicto en una frase
Trabajo muy riguroso y publicable. Las cifras principales que he recalculado cuadran al euro, las fuentes son oficiales y los hechos jurídicos que he contrastado externamente son correctos. Lo que falta no es rigor de fondo, sino 6-7 aclaraciones antes de LinkedIn / web, porque son justo los puntos donde un lector atento o un fiscalista te va a discutir.

## 1. Rigor de los datos — lo que he recalculado y cuadra

Escala del ahorro 2026 usada: 19% hasta 6.000 €, 21% hasta 50.000 €, 23% hasta 200.000 €, 27% hasta 300.000 €, 30% por encima.

| Caso | Cálculo rehecho | Resultado en el artículo | Estado |
|---|---|---|---|
| Madrid 2007: 307.594 € → 433.472 € | Ganancia 125.878 € | IRPF 27.832 € | Cuadra: 1.140 + 9.240 + 17.452 = 27.832 € |
| Madrid 2007 con gastos: compra +10%, venta −3% | Ganancia 82.114 € | IRPF 17.766 € | Cuadra: 1.140 + 9.240 + 7.386 = 17.766 € |
| Madrid 2019: 260.458 € → 433.472 € | Ganancia 173.014 € | IRPF 38.673 €, tipo efectivo real 36% | Cuadra: 1.140 + 9.240 + 28.293 = 38.673 €. Ganancia real implícita 107.425 €, factor IPC implícito 1,252 |
| España 200.000 € → 267.200 € | Ganancia 67.200 € | IRPF 14.336 € | Cuadra exacto |
| Reinversión, mismo caso | 150.000 € reinvertidos → base 29.475 € → 6.070 €; 200.000 € → base 16.901 € → 3.429 € | 6.070 € / 3.429 € / 0 € | Cuadra |
| Álava 2007 | 200.000 € × 1,489 = 297.800 € > 267.200 € | Cuota 0 € | Cuadra. Coeficiente 1,489 para 2007 en 2026 confirmado en la tabla foral |
| Pensionista 20.000 €, depósito 2,09%, IPC 2,77% | Intereses 418 €, IRPF 79 €, inflación 554 €, resultado aprox. −215 €; exacto −210 € | −215 € aprox., −210 € exacto | Cuadra, y el matiz aproximado/exacto está bien explicado |
| Intereses 2021-2024 | 11.591 M € × 19% = 2.202,3 M € | Al menos 2.202 M € | Cuadra. Suma por años del gráfico 8: 1.146 + 1.161 + 2.759 + 6.525 = 11.591 M € |
| Plusvalías inmuebles 2024 | 13.178 M € × 48% × 21% = 1.328 M €; × 87% × 21% = 2.408 M € | Estimación 1.300-2.400 M € | Cuadra, ver §3 sobre que es una estimación |
| Vivienda España 2007-hoy | +33,6% en euros frente a +47,1% IPC → real −9,2% | −9,2% | Cuadra: 1,336 / 1,471 − 1 = −9,18% |
| 1.000 € enero 2002 → sep 2026 | IPC 58,717 → 104,978, factor 1,7879 | 559 € | Cuadra: 1.000 / 1,7879 = 559,33 € |
| Gráfico 11, piso 2002: 150.000 € → 295.946 € | Ganancia 145.946 € → IRPF 32.448 €; descontando inflación, IRPF 6.949 € | 32.448 € / 32.067 € / 6.949 € | Cuadra. Ahorro por actualizar escala: 381 €; por descontar inflación: 25.499 € |
| Quién lo paga 2024 | 0,51 + 0,67 + 0,48 + 0,87 + 1,19 = 3,72 M de 6,79 M = 54,7%; tramo 12.000-30.000 €: 0,87 + 1,19 = 2,06 M; 968 M € × 19% = 184 M € | 54,7%, 2,06 M, al menos 184 M € | Cuadra |
| Compraventas 2007-2008 | 775.300 + 552.080 = 1.327.380 | 1.327.380 | Cuadra |

## 2. Hechos externos contrastados — todos correctos

- STC 67/2023, de 6 de junio de 2023: desestima la cuestión del TSJ de Andalucía contra la Ley 26/2014. Inflación media usada por el Tribunal: 2,37% anual 2004-2014 y 1,80% 2014-2023, lejos de situación extrema. Voto particular: correcto.
- Ley 26/2014: suprime los coeficientes de actualización desde 2015. Correcto.
- Escala del ahorro 2026: 19 / 21 / 23 / 27 / 30%, con el tramo del 30% desde 2025 (Ley 7/2024). Correcto.
- Álava: coeficiente 2007 = 1,489 para transmisiones en 2026, Decreto Foral 41/2025. Correcto.
- Portugal: coeficientes de desvalorización monetaria, solo si se ha tenido más de 24 meses. Correcto.
- Reino Unido: indexation congelada en abril de 1998, sustituida por taper relief, y ambas suprimidas en 2008. Correcto.
- IPC enero 2002 - septiembre 2026: +78,8%, 1.000 € → 1.787,86 €. Correcto.

No he podido re-ejecutar el código desde el PDF solo, pero el repo existe, es público y su README detalla fuentes, series (INE IPC290751, IPV, BdE cuadros 19.7 / 19.10 / 22.25, AEAT partidas 027 y 030, etc.) y supuestos por gráfico. Eso es un punto fuerte para la web: enlázalo en cada gráfico, no solo al final.

## 3. Puntos a corregir antes de publicar — por prioridad

### A. La pérdida real está en euros de hoy, y no lo dices
Madrid 2007: dices que pierde “unos 19.000 €”. Si un lector hace 433.472 / 1,47 − 307.594 obtiene −12.700 € y pensará que hay un error. Tu cifra es en euros de 2026: 307.594 × 1,471 − 433.472 = 18.999 €. Lo mismo en el caso España (27.055 €) y en el IBEX 2007 (9.598 €).
Corrección: una frase en la definición de ganancia real — “las pérdidas reales de este artículo están expresadas en euros de hoy (precio de compra actualizado menos precio de venta), no en euros del año de compra” — y repetirlo en el pie del gráfico 1.

### B. “Hoy” no es la misma fecha en todo el artículo
Vivienda: venta en 2026 T2. Bolsa y Letras: venta / vencimiento en septiembre de 2026. Depósitos: hasta 2025. En noviembre de 2026 está bien, en una web en 2027 “hoy” caduca.
Corrección: en portada / subtítulo, “Datos hasta septiembre de 2026 (vivienda: 2º trimestre de 2026)” y sustituir “hoy” por “en septiembre de 2026” en los casos clave.

### C. El gráfico 9 (48%-87%) es la estimación más débil — preséntalo como tal
13.178 M € de plusvalías en 2024, sin dato de tenencia por operación. Aplicar a todo el total un único supuesto de tenencia (10, 15 o 17,7 años) y un tipo único del 21% da un rango útil, pero no una medición. La media de 17,7 años no implica que la venta típica tuviera esa tenencia: la distribución está sesgada.
Corrección: en el título del gráfico, “si todas las ventas hubieran tenido esa tenencia” y en el texto mantener “es una estimación, no una recaudación medida”, que ya dices en la parte de coste, pero no junto al gráfico.

### D. Gráfico 1: dos celdas que van a generar preguntas
- Palma 2007: “gana 1.265 € reales y paga 21.560 €”. Es el único caso con ganancia real casi cero y una cuota enorme en proporción. Es matemáticamente posible (denominador diminuto), pero sin una nota parece un error de datos.
- “Sin ganancia” en gris (Zaragoza, Valladolid, Murcia 2007): ¿significa ganancia nominal cero, o pérdida en euros y por tanto cuota cero? Acláralo en la leyenda: “sin ganancia en euros (precio de venta ≤ precio de compra)”.
- El texto dice “entre un cuarto y más de la mitad” para el resto, pero hay celdas al 65%, 78% y 93%. Cambia a “entre un cuarto y más de la mitad en la mayoría, con picos del 65-93%”.

### E. Gráfico 4: la tabla no coincide con el gráfico
La tabla de la página 5-6 lista 4 casos. El gráfico añade dos que no se explican en el cuerpo: “Igual, con 60.000 € de hipoteca pendiente: 3.776 €” y “Mayor de 65: 0 €”, además del contraste de 2013. El caso de la hipoteca solo se entiende por el pie en letra pequeña (“importe obtenido = venta − principal pendiente”).
Corrección: o incluye esos dos casos en la tabla con una línea de explicación, o quítalos del gráfico. Y unifica el orden: en la tabla va primero 150.000 € y luego 200.000 €; en el gráfico, al revés.

### F. Gráfico 8: el lector sumará 2019-2024 y no le saldrá 11.591 M €
El gráfico incluye 2019 y 2020 como contexto, pero el titular y el total son solo 2021-2024. La suma de las 6 barras es 14.192 M €.
Corrección: rotular 2019-2020 como “contexto” o poner en el subtítulo “total 2021-2024: 11.591 M €; 2019-2020 solo como referencia”. Detalle menor: la suma de los IRPF por año da 2.203 M € por redondeo, frente a 2.202 M € del texto. Unifica a 2.203 o pon “≈2.200”.

### G. Dos series de depósitos distintas sin avisar en el cuerpo
Gráfico 7 (depósitos 2003-2025): TEDR de nuevas operaciones, Banco de España cuadro 19.7.
Gráfico 8: tipo medio de saldos vivos, cuadro 19.10 (2,09% en 2024).
En los pies está, en el cuerpo no. Un lector que compare el 2024 de un gráfico con el del otro se lía.
Corrección: una frase — “en este gráfico uso el tipo de las nuevas operaciones; en el agregado uso el de los saldos vivos, que es el que paga de media el stock de depósitos”.

### H. Gráfico 6 (Letras) es el más difícil de leer
Cuatro líneas escalonadas que se cruzan, sombreado rosa, eje temporal sin etiquetas legibles en el PDF y un segundo panel (Letras en manos de hogares) con una escala temporal distinta que llega hasta 2026, cuando las subastas analizadas terminan en septiembre de 2025.
Corrección para web: separa en dos gráficos, o deja solo el panel superior con eje de fechas legible (may 2022, ene 2023, etc.) y mueve el panel de tenencias a un gráfico aparte. Es el único gráfico que en LinkedIn no funcionará como imagen única.

### I. La cita de 1981 necesita la frase exacta
Dices: “En 1981, el propio Tribunal dijo que el IRPF debía gravar incrementos reales, no puramente monetarios (STC 27/1981, recordada en la STC 221/1992)”. Tu propio README, en cambio, resume la STC 221/1992 como “desestima: avala el principio nominalista salvo inflación extrema”. Ambas cosas pueden convivir, pero tal como está redactado un fiscalista te lo va a discutir.
Corrección: cita la frase literal con su contexto (qué caso era, qué dijo exactamente el Tribunal) o rebaja la formulación a “hay doctrina anterior que apunta en otra dirección, aunque el Tribunal la ha matizado después”.

### J. Matices que faltan (una línea cada uno, no un capítulo)
- Plusvalía municipal (IIVTNU): el vendedor paga además ese impuesto local. Si no lo mencionas, alguien pensará que 27.832 € es el impuesto total de la venta.
- Coeficientes de abatimiento para compras anteriores al 31-12-1994: siguen existiendo con límite de 400.000 €. Tus casos de 2007 no se ven afectados, pero un lector con una casa de los 80 sí.
- Compensación de pérdidas: en el agregado de inmuebles dices “sin descontar las pérdidas que se compensan” en la parte de coste, repítelo junto al gráfico 9.
- En el gráfico 3, Navarra y País Vasco aparecen en gris como “régimen foral”, pero no queda claro que en Álava la cuota es cero porque la ganancia actualizada es negativa, no porque el tipo foral sea cero.

### K. Repo: la numeración interna no coincide con la del artículo
En el README los scripts se comentan como “gráfico 6, 7, 8…” con una numeración antigua (ciudades = gráfico 8 en el script, gráfico 1 en el artículo; IBEX = 9 en el script, 5 en el artículo). Para que cualquiera pueda reproducirlo, renumera los comentarios o añade una tabla de equivalencias en el README.

### L. Tono: “trampa”
El título “Cómo funciona la trampa” es eficaz como gancho, pero en LinkedIn / web profesional resta neutralidad a un trabajo que por lo demás es muy sobrio. Sugerencia: “Cómo funciona el mecanismo” en el cuerpo, y reserva “trampa” / “impuesto invisible” para el titular y el post.

## 4. Gráficos — valoración general

Muy buen nivel. Paleta consistente (azul = real / ganancia, naranja = inflación / pierde y paga), fuente en letra pequeña en cada gráfico, y cada gráfico tiene un titular que ya es una conclusión, no solo una descripción. Eso es lo que hace que funcionen en LinkedIn.

De mejor a más mejorable:
1. Gráfico 2 (1.000 € 2002-2026): el mejor. Una línea, un número, 559 €. Perfecto para LinkedIn.
2. Gráfico 11 (actualizar escala vs descontar inflación): 32.448 € vs 32.067 € vs 6.949 €. Imbatible para entender que el problema es la base, no los tipos.
3. Gráfico 3 (territorios 2007): muy claro visualmente, con España en negrita como ancla.
4. Gráfico 9 (48%-87%): claro, pero ver §3.C.
5. Gráfico 1 (ciudades, heatmap): potente, pero denso. En móvil las celdas con texto (“pierde y paga 27.832 €”) se leen mal. Para web, hazlo interactivo o divídelo por año de compra.
6. Gráfico 5 (IBEX): bueno, pero las etiquetas “>100%” y “pierde” en 1998-2000 y 2006-2007 son diminutas, y la barra rayada de pérdida real bajo el eje se entiende mal sin leer el texto. Añade “sin dividendos” en el título del gráfico, no solo en el pie.
7. Gráfico 6 (Letras): ver §3.H. El más difícil.
8. Gráfico 10 (quién lo paga): correcto, pero mezcla dos unidades: la altura es nº de declaraciones y el texto bajo cada barra es el interés medio en €. En web, separa el interés medio en una segunda serie o en una tabla.

Accesibilidad: el naranja sobre blanco y el azul oscuro con texto blanco pasan bien, pero en el gráfico 1 el texto blanco sobre azul oscuro en celdas pequeñas es lo primero que se pierde al comprimir para LinkedIn. Exporta los gráficos para LinkedIn a 1200 px de ancho mínimo y comprueba la legibilidad al 50%.

## 5. Comprensión, estructura y organización

### Lo que funciona muy bien
- Gancho inmediato: un caso concreto (Madrid 2007, 27.832 € pagando con pérdida) antes que la teoría.
- Definición en dos líneas (nominal vs real) justo después del gancho, con ejemplo de 1.000 €.
- Estructura en tres caras (vivienda / bolsa / ahorro) + agregado + quién lo paga + tribunales + arreglo + cierre con preguntas. Es la estructura clásica de un buen ensayo divulgativo y se sigue sin perderse.
- Anticipación de objeciones: reinversión, “compraste en el pico”, hipoteca, coste de corregirlo. Eso es lo que distingue un estudio serio de un post de opinión.
- Cierre con tres preguntas y calculadora: convierte al lector en protagonista sin pedirle nada.
- Lenguaje llano, frases cortas, cifras redondeadas en el cuerpo (“unos 19.000 €”) y exactas en gráficos y tablas. Muy buen equilibrio.

### Lo que se puede mejorar para web
- Falta un TL;DR de 5 líneas al principio (qué has encontrado, en qué te basas, qué propones). En web, el 80% solo leerá eso y el gráfico 2.
- Falta un índice con anclas. Con 16 páginas, en web es imprescindible.
- La metodología al final es demasiado corta para el nivel del trabajo: remite al repo, pero en la propia página debería haber una caja “Cómo lo he calculado en 30 segundos”: qué IPC en cada caso, qué fecha de venta, qué escala, qué se excluye (gastos, exenciones, abatimiento).
- Las 11 figuras se citan como “Gráfico N” en el texto, pero en el PDF los pies de gráfico repiten el título. En web, usa un solo título por gráfico y numéralos igual en texto y en figura.
- Añade un glosario mínimo en un desplegable: ganancia nominal, ganancia real, base del ahorro, coeficiente de actualización, exención por reinversión. No porque el texto no se entienda, sino para SEO y para quien llega desde LinkedIn sin contexto.

## 6. Para LinkedIn — borrador listo para publicar

> Compré un piso en Madrid en 2007 por 307.594 € y lo vendo hoy por 433.472 €.
>
> En euros, gano 125.878 €.
> En poder adquisitivo, pierdo unos 19.000 €.
>
> Y aun así pago 27.832 € de IRPF.
>
> No es un error. Hacienda calcula la ganancia en euros y no descuenta la inflación.
>
> Lo he medido con datos del INE, el Banco de España y la Agencia Tributaria, en vivienda, bolsa y ahorro:
>
> — En 13 de 17 territorios, quien compró en 2007 vende hoy con más euros y menos poder adquisitivo, y paga igual.
> — De 2021 a 2024, los ahorradores pagaron al menos 2.202 millones de € de IRPF por intereses, en años en que el depósito medio perdía frente a la inflación.
> — El 55% de las declaraciones con intereses son de rentas de 30.000 € o menos. No es cosa de ricos.
>
> Todo está en abierto, con datos y código, para que cualquiera lo compruebe. Y hay una calculadora para hacer la cuenta con tu propia casa.
>
> ¿Te parece razonable que un impuesto sobre la renta grave una ganancia que, en lo que puedes comprar con ella, no existe?
>
> [enlace al artículo / calculadora / repo]

Notas para el post: imagen = gráfico 2 (1.000 € → 559 €) o gráfico 11 (32.448 € vs 6.949 €). No uses el heatmap de ciudades como imagen principal: en el feed no se lee. Publica entre semana por la mañana, y en el primer comentario deja los tres enlaces (artículo, calculadora, repo) para no penalizar el alcance del enlace en el post.

## 7. Para la web personal — estructura propuesta

1. Portada: título, TL;DR de 5 líneas, fecha de corte de los datos, botones: Leer / Calculadora / Datos y código.
2. El caso de Madrid (con gráfico 1 y calculadora incrustada).
3. Cómo funciona: nominal vs real, gráfico 2.
4. Vivienda (gráfico 3 + reinversión, gráfico 4).
5. Bolsa (gráfico 5).
6. Ahorro: Letras (gráfico 6, rediseñado) + depósitos (gráfico 7).
7. Cuánto suma (gráficos 8 y 9, con el aviso de estimación del 9).
8. Quién lo paga (gráfico 10 + ejemplo pensionista).
9. Qué dicen los tribunales.
10. Cómo se arregla (gráfico 11 + objeciones + coste).
11. Haz tus cuentas (calculadora a pantalla completa).
12. Metodología y fuentes (con enlaces directos a cada serie, no solo al repo).
13. Descargas: PDF, datos en CSV, gráficos en PNG.

Cada gráfico en web: título-conclusión, gráfico, pie con fuente y fecha, y enlace “ver datos de este gráfico” al CSV del repo.

## 8. Lista de cambios antes de publicar (en orden)

1. Añadir la frase sobre pérdidas reales en euros de hoy (§3.A).
2. Fijar fecha de corte en portada y sustituir “hoy” (§3.B).
3. Reescribir el pie del gráfico 9 como estimación con supuesto explícito (§3.C).
4. Nota al pie en Palma 2007 y aclarar “sin ganancia” en el gráfico 1 (§3.D).
5. Unificar tabla y gráfico 4 (§3.E).
6. Rotular 2019-2020 como contexto en el gráfico 8 (§3.F).
7. Añadir la frase sobre las dos series de depósitos (§3.G).
8. Rediseñar o dividir el gráfico 6 (§3.H).
9. Verificar la cita literal de la STC 27/1981 (§3.I).
10. Añadir las líneas sobre plusvalía municipal y abatimiento pre-1994 (§3.J).
11. Renumerar comentarios de scripts en el README (§3.K).
12. Cambiar “trampa” por “mecanismo” en el cuerpo (§3.L).

Con los puntos 1-6 hechos, lo publicaría sin dudar en LinkedIn y en la web. El resto es pulido.
