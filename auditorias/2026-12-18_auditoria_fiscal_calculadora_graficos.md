Auditoría completa. Veredicto corto: **fiscalmente es sólido y las cifras principales cuadran; no he encontrado un error que invalide la tesis**. Lo que sí hay son tres tipos de riesgo: titulares más absolutos que los supuestos que los sostienen, una cota inferior que no es estrictamente cota inferior, y detalles de la calculadora y los gráficos que pueden hacer que un lector entienda mal una cifra correcta.

Alcance: leí el artículo publicado entero, recalculé sus ejemplos, probé la calculadora en vivo con seis casos y revisé los 12 gráficos en escritorio. El móvil no pude emularlo directamente, así que lo que digo de móvil es inferencia a partir de los tamaños medidos, no una prueba en dispositivo.

**Lo que cuadra**

- Madrid 2007: 307.594 € → 433.472 €, ganancia nominal 125.878 €, compra actualizada 452.555 €, pérdida real −19.083 € e IRPF 27.832 €. La calculadora reproduce exactamente eso con «Todo el año» en la compra y «Abr-jun» 2026 en la venta, como promete su metodología.
- Con gastos de compra del 10 % y de venta del 3 %, el IRPF baja a 17.766 € y la pérdida real sube a unos −77.342 €. Importante: la calculadora actualiza con el IPC **precio más gastos de compra**, que es lo correcto para la ganancia real; no comete el error de actualizar solo el precio.
- Madrid 2019: IRPF 38.673 €, un 22,4 % efectivo sobre la ganancia nominal y en torno al 36 % sobre la real. El titular «no el 22 % que dice la ley» es una simplificación aceptable si se entiende que 19-23 % es la escala y 22,4 % el tipo medio nominal de ese caso.
- Reinversión: con venta de 267.200 € y compra de 150.000 € salen 6.070 €; con 60.000 € de hipoteca pendiente, 3.776 €; con 200.000 € reinvertidos, 3.429 €; mayor de 65 años, 0 €. La fórmula proporcional y la resta del principal pendiente del importe obtenido son correctas.
- La escala del ahorro usada, 19/21/23/27/30 % con el último tramo desde 300.000 €, es la vigente desde 2025. La calculadora acierta también en pérdida nominal —IRPF 0, sin tipos efectivos absurdos— y en el cambio de tramo: ganancia de 7.000 €, IRPF 1.350 €.
- Álava, Portugal y Reino Unido están bien contados en lo esencial, y el resumen de la STC 67/2023, con la inflación media del 2,37 % y el 1,80 % que usó el Tribunal, es fiel.

**Matices fiscales que corregiría**

1. **«Al menos 2.202 millones» no es una cota inferior estricta.** Es 11.591 millones de intereses por el 19 %, pero la cuota real puede quedar por debajo del 19 % de esos intereses por el mínimo personal y familiar, la compensación de pérdidas y otras deducciones; la propia escala se aplica minorada por el mínimo. Que excluyas a no declarantes y a País Vasco y Navarra empuja en sentido contrario, pero no convierte el producto en un mínimo garantizado. Más defendible: «unos 2.200 millones si esos intereses tributaran al 19 % sin compensaciones ni mínimo». Lo mismo, en pequeño, para la pensionista del depósito y para los tipos efectivos de vivienda y bolsa: suponen que esa es la única renta del ahorro y que el mínimo ya está absorbido. La calculadora lo dice; el artículo debería decirlo también en metodología, no solo «sin gastos ni exenciones».

2. **Los titulares absolutos necesitan sus supuestos al lado.** «En bolsa, el IRPF nunca baja del 23 % de la ganancia real» vale para tu simulación: 50.000 € en aportaciones mensuales, IBEX de precios sin dividendos, sin costes y sin otras rentas. Con dividendos, la ganancia económica total es mayor y el tipo efectivo sobre ella baja, aunque los dividendos tributen aparte. Igual con el «mínimo 26 %» de vivienda: valores medios de tasación, sin exenciones y, en el caso base, sin gastos. El artículo lo matiza después, pero el resumen de cinco líneas debería llevar «sin exenciones, con valores medios».

3. **Reinversión: la etiqueta del campo puede inducir a error.** Lo reinvertido es el valor total de adquisición de la nueva vivienda, aunque se financie con préstamo, no solo el dinero en efectivo que pones. Si el usuario introduce solo su aportación, la calculadora le dará un IRPF demasiado alto. Renombraría el campo a «Precio total de la nueva vivienda, aunque la financies». Faltan también, como aviso visible, habitar la nueva en 12 meses y que la vendida puede haber sido habitual hasta dos años antes.

4. **Faltan mejoras y amortizaciones.** La calculadora solo tiene precio y gastos. Una reforma que sea mejora aumenta el valor de adquisición y, si el inmueble estuvo alquilado, la amortización mínima reduce ese valor. Para un usuario real es una omisión más importante que varias de las que sí avisas. Al menos un aviso junto al formulario; idealmente, un campo de mejoras.

5. **Abatimiento y régimen foral llegan tarde.** Si introduces una compra de 1990, la calculadora da 14.336 € sin ningún aviso junto al resultado; la advertencia está abajo, en «Lo que no tiene en cuenta». Un residente en Álava o un comprador anterior a 1995 ve primero una cifra segura y después el caveat. Además, el glosario omite que el abatimiento solo reduce la parte de ganancia generada hasta el 19 de enero de 2006. Y en el ejemplo de Álava conviene decir «un residente en Álava», porque el IRPF aplicable depende de la residencia, no de dónde esté el piso.

6. **Dos precisiones menores.** El denominador «13 de 17 territorios de régimen común» se entiende mal si no aclaras que incluye Ceuta y Melilla y excluye País Vasco y Navarra. Y de Portugal dices que solo aplica a bienes tenidos más de dos años, pero no que solo tributa el 50 % de la ganancia; la comparación queda incompleta a tu favor.

**Calculadora: cálculo bien, presentación mejorable**

- El ejemplo por defecto no se etiqueta como ejemplo hasta que ves el botón «Volver al ejemplo». Un usuario puede creer que esos 150.000 € son suyos o una media oficial.
- El banner del ejemplo mezcla numeradores: «11.261 € de IRPF por inflación · 55,8 % de tu ganancia real». Los 11.261 € son la diferencia entre el IRPF actual y el hipotético, pero el 55,8 % es el IRPF total dividido por la ganancia real. Juntos sugieren que 11.261 € es el 55,8 %, cuando es el 35,2 %. Es el error de presentación más serio de la página.
- Cuando la inflación supera a la ganancia, la barra dice «100 % es inflación» aunque la parte de inflación sea el 115 % de la ganancia nominal. Visualmente capar tiene sentido; la etiqueta debería decir «toda la ganancia, y más».
- Si introduces una venta anterior a la compra o dejas precios a cero, aparece el aviso pero **el resultado anterior sigue en pantalla sin atenuar**. Alguien puede copiar una cifra que ya no corresponde a sus datos.
- En escritorio ancho ya se truncan «Todo el año» y «Compro otra vivienda habitual» en los desplegables. Son justo las dos elecciones no numéricas más importantes.
- La frase de veredicto para mayores de 65 dice en esencia «y aun así pagas 0 €», que contradice la exención. Y hay una diferencia de 1 € entre la ganancia con gastos del artículo, 82.114 €, y la de la calculadora con los gastos redondeados, 82.115 €. Irrelevante, pero en un estudio que presume de reproducibilidad conviene que coincidan.

**Comprensión del estudio**

Es su punto fuerte. El arranque con Madrid, el resumen en cinco líneas, explicar el mecanismo antes de las tres caras, responder objeciones —reinversión, hipoteca, comprar en el pico, constitucionalidad— y cerrar con glosario y metodología es una estructura que un no especialista puede seguir. Las cifras reales en euros de la fecha de venta están bien definidas y se usan con consistencia, salvo el ejemplo de la pensionista, donde la «fórmula exacta» de −210 € cambia silenciosamente a euros de partida frente a los −215 € en euros corrientes.

Donde se hace cuesta arriba es en la densidad acumulada: vivienda, bolsa, Letras, depósitos, agregados, distribución por renta, tribunales y reforma en una sola pieza. Cada sección se entiende; el conjunto exige releer. El argumento de la hipoteca —«el banco ya cobró por ello en los intereses»— es el más débil del texto: el interés nominal compensa en parte la inflación, pero no elimina la asimetría fiscal que tú mismo señalas después. Lo dejaría como objeción abierta, no como refutada.

**Gráficos**

El sistema visual es coherente: naranja para inflación e impuesto, azul para lo real, etiquetas directas y títulos que concluyen. Los más claros son el 12, el 8, el 3 y el patrón del 7. Los problemas son de legibilidad, no de concepto:

- El pie en cursiva sobre cada gráfico y el título dentro de la imagen dicen casi lo mismo con palabras distintas: duplican en vez de complementarse.
- Subtítulos, fuentes y leyendas dentro de la imagen se leen a unos 7-10 px en escritorio. En una columna de móvil de unos 340 px bajarían a 4-6 px, ilegibles sin zoom, y las imágenes no enlazan a una versión ampliada. Es mi principal reserva y conviene comprobarla en tu teléfono.
- El gráfico 2, el mapa de calor de 15 ciudades, es el menos legible: porcentajes blancos sobre azul pálido, celdas naranjas con dos líneas diminutas y la celda de Palma con tres. Se entiende el patrón, no los valores.
- El 6, IBEX por año, es el más denso; el 4 esconde la explicación de puntos y barras en un subtítulo de cuatro líneas; en el 9 el segmento naranja dentro de la barra azul puede leerse como un apilado; en el 10 el aviso clave «es un rango, no una medición» va en letra pequeña gris; el 12 deja media imagen en blanco y su tabla lo duplica, igual que la tabla duplica el gráfico 5. Duplicar en tabla es bueno para accesibilidad, pero entonces el gráfico debería aportar algo más que la tabla.
- Los ejes truncados de los gráficos 1 y 3 exageran visualmente la caída. En gráficos de líneas es defendible si el eje está rotulado, pero en un estudio contra las ilusiones monetarias conviene no dar ese flanco.

**Valoración**

- Exactitud fiscal del artículo: **8,5/10**. Cálculo de la calculadora: **9/10**. Comprensión del estudio: **8/10**. Calculadora como producto: **7/10**. Gráficos en escritorio: **7,5/10**; en móvil, pendiente de tu comprobación, probablemente **5,5/10** por el texto interno.

Si solo arreglaras cinco cosas, en este orden: el banner que mezcla numeradores, el resultado obsoleto tras un error, los avisos de abatimiento/foral junto al resultado, el «al menos» de los 2.202 millones y una versión ampliable o simplificada del gráfico 2 para móvil.

Y sobre la autoría, me mantengo en lo de antes: humano con asistencia de IA en la revisión, que es además lo que el propio artículo declara.