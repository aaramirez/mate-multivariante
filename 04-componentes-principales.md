---
titulo: "Análisis de componentes principales"
curso: "Análisis multivariante"
posicion: "Capítulo 04 de 11"
url: https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Análisis de componentes principales

*Quince indicadores de sesenta ciudades no caben en una hoja, pero casi todo cabe en un plano: los dos primeros ejes guardan el $78{,}34\,\%$ de la inercia de la nube. El eje 1 es el **desarrollo** (la canasta, el ingreso, los médicos y el alquiler suben juntos; la informalidad y el desempleo bajan) y el eje 2 es el **clima**, de norte a sur. Este capítulo demuestra por qué los ejes de inercia máxima son los vectores propios de la matriz de correlaciones (Pearson, que minimiza distancias, y Hotelling, que maximiza varianzas, llegan al mismo lugar), que la varianza de cada componente es su valor propio, que la correlación de un indicador con un eje es $\sqrt{\lambda_k}\,u_{jk}$ (y por eso todas las flechas caen dentro del círculo), y cómo decidir cuántos ejes valen la pena: el tercer valor propio, $1{,}2849$, pasa el criterio de Kaiser y no pasa el análisis paralelo. Al final se ubican en el plano ciudades y variables que no participaron en el cálculo y se mide, con el valor test, cuánto se aparta cada región de lo que daría el azar.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html.

El material de Matemática está en proceso de curado: puede tener errores.

En el [cap. 2](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html) se vio que toda tabla produce dos nubes y que el mejor plano para mirarlas sale de una descomposición en valores singulares (SVD, *singular value decomposition*). Aquí se aplica al caso más usado: una tabla de **medidas** (60 ciudades por 15 indicadores) con la métrica euclídea sobre variables centradas y reducidas. El método es el **análisis de componentes principales** (ACP, *principal component analysis*, PCA), y este capítulo es su dueño: cómo se interpreta, cuántos ejes se conservan y cómo se ubica lo que no participó en el cálculo. Lo del [cap. 1](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html) (la tabla $Z$, la matriz $R$) y del cap. 2 (valores propios, fórmulas de transición, Eckart-Young, contribuciones y $\cos^2$) se usa y se enlaza.

Se usan las convenciones del curso: la tabla $X$ de $n=60$ ciudades por $p=15$ indicadores se centra y se reduce con pesos $1/n$ y queda $Z$; la matriz de correlaciones es $R=Z^\top Z/n$ y su traza vale $p=15$. Si $R=U\Lambda U^\top$ es su descomposición espectral, $\lambda_1\ge\lambda_2\ge\cdots$ son los valores propios y las columnas $u_1,u_2,\dots$ de $U$ son los **ejes** (vectores propios de norma 1). Se llama $F_{ik}=z_i^\top u_k$ a la **coordenada** de la ciudad $i$ en el eje $k$ y $G_{jk}=\sqrt{\lambda_k}\,u_{jk}$ a la del indicador $j$.

*Diagrama: **El ACP en cinco pasos.** De la tabla de $60\times15$ a $Z$, a la matriz de correlaciones $R$, a sus valores y vectores propios ($8{,}4533$; $3{,}2971$; $1{,}2849$…) y a las coordenadas de las ciudades y de los indicadores. A la derecha, lo que sale de cada paso y las cinco reglas para decidir cuántos ejes conservar, con lo que da cada una en las ciudades.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#04-diagrama-1))

## El enfoque geométrico de Pearson (1901) y el estadístico de Hotelling (1933)

> **Imagínalo así.** Resumir a un grupo de personas con una sola medida es elegir una de muchas maneras posibles, y la buena es la que **conserva las diferencias**: un resumen que pone a todos iguales no sirve. Elegir el eje donde los puntos quedan más separados o el eje al que están más cerca parece distinto; este capítulo prueba que es lo mismo.

Karl Pearson, en 1901, buscó la **recta (y el plano) de ajuste más cercano** a un conjunto de puntos: la que minimiza la suma de las distancias al cuadrado de los puntos a ella. Harold Hotelling, en 1933, partió de otra idea, la estadística: construir variables nuevas, sin correlación entre sí, que **acumulen la mayor varianza posible**. Los dos nombres del mismo método se explican con Pitágoras. Con dos indicadores ya se ve: el ingreso y el alquiler estandarizados de las 60 ciudades tienen correlación $r=0{,}8576$ y la nube es una elipse alargada a lo largo de la diagonal.

*Diagrama: **Dos indicadores, un eje.** El ingreso y el alquiler estandarizados de las 60 ciudades. El primer eje principal es la diagonal; su valor propio es $1+r=1{,}8576$ y el del segundo, $1-r=0{,}1424$. Para La Capital se dibuja su proyección sobre el eje y las dos distancias del teorema de Pitágoras. Pearson minimiza la parte que se queda fuera del eje (la distancia en rojo); Hotelling maximiza la que cae sobre él (la sombra en verde).* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#04-diagrama-2))

**Proposición 4.1** (Pearson y Hotelling coinciden). Sea $Z$ la tabla centrada con pesos $1/n$ y $u\in\mathbb R^p$ un vector de norma 1. Se llama $a(u)=\frac1n\sum_i(z_i^\top u)^2$ a la inercia proyectada sobre la recta de $u$ y $d(u)=\frac1n\sum_i\|z_i-(z_i^\top u)u\|^2$ a la inercia que queda fuera de ella. Entonces

$$
\begin{aligned}a(u)&=u^\top Ru,\\ a(u)+d(u)&=\frac1n\sum_i\|z_i\|^2\\&=\operatorname{tr}R=p .\end{aligned}\tag{4.1}
$$

La segunda igualdad vale para todo $u$. En consecuencia, minimizar $d(u)$ (Pearson) y maximizar $a(u)=u^\top Ru$ (Hotelling) son el mismo problema, y su solución es el vector propio $u_1$ de $R$ con el mayor valor propio, con $a(u_1)=\lambda_1$.

**Demostración · [Proposición 4.1](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#mv04-prop-pearson-hotelling).** Para cada punto, el vector $z_i$ se descompone en su parte sobre la recta, $(z_i^\top u)u$, y su parte perpendicular $z_i-(z_i^\top u)u$, que son ortogonales porque $u^\top\bigl(z_i-(z_i^\top u)u\bigr)=z_i^\top u-z_i^\top u\,\|u\|^2=0$. Por Pitágoras, $\|z_i\|^2=(z_i^\top u)^2+\|z_i-(z_i^\top u)u\|^2$. Se promedia sobre $i$: el primer sumando da $a(u)$ y el segundo $d(u)$, y el promedio de $\|z_i\|^2$ no depende de $u$. Es la traza de $R$, porque $\frac1n\sum_i\|z_i\|^2=\operatorname{tr}\bigl(\frac1nZ^\top Z\bigr)$. Además $a(u)=\frac1n\sum_iu^\top z_iz_i^\top u=u^\top\bigl(\frac1nZ^\top Z\bigr)u=u^\top Ru$. Como $a+d=p$ es constante, $d$ es mínimo exactamente donde $a$ es máximo. Que el máximo de $u^\top Ru$ con $\|u\|=1$ es $\lambda_1$ y se alcanza en $u_1$ se demostró en el [cap. 2](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html) (con multiplicadores de Lagrange y con el teorema espectral). $\blacksquare$

∎

Con dos indicadores todo se calcula a mano. Si $R=\begin{pmatrix}1&r\\r&1\end{pmatrix}$, el polinomio característico es $(1-\lambda)^2-r^2$ y los valores propios son $1\pm r$, con ejes $(1,1)/\sqrt2$ y $(1,-1)/\sqrt2$: la diagonal y su perpendicular, sea cual sea $r>0$. El eje 1 guarda $(1+r)/2=92{,}9\,\%$ de la inercia y es un promedio de los dos indicadores. Con 15 indicadores la idea es la misma: **un eje es una combinación de indicadores, la que más separa a las ciudades**; el eje 2 es, entre las direcciones perpendiculares al 1, la de mayor inercia, y así sucesivamente.

## Ajuste de la nube de individuos y de la nube de variables

> **Imagínalo así.** Una nube de mosquitos que no se puede mirar de frente se fotografía buscando el ángulo desde el cual su sombra sobre la pared es lo más ancha posible: es donde menos puntos se encima.

La nube de **individuos** son las 60 ciudades como puntos $z_i\in\mathbb R^{15}$, con su centro de gravedad en el origen y una inercia total de $p=15$. El plano de mejor ajuste es el generado por $u_1$ y $u_2$ y guarda $\lambda_1+\lambda_2=8{,}4533+3{,}2971=11{,}7504$, el $78{,}34\,\%$. Que ese sea el mejor plano entre todos es el resultado de Ky Fan del [cap. 5](https://aaramirez.github.io/mate-multivariante/05-componentes-multidimensionales.html). Cada ciudad se dibuja con sus coordenadas $(F_{i1},F_{i2})$.

> **Laboratorio interactivo: La nube de ciudades en 3D: gira el plano de proyección hasta que la inercia proyectada sea máxima y compáralo con el primer plano principal**
>
> La nube de las 60 ciudades en las tres primeras coordenadas principales (que guardan $13{,}0352$ de la inercia de 15) está en un cubo que se gira arrastrando. Un disco semitransparente es el plano de proyección: sus dos deslizadores mueven la dirección de su normal. A la derecha se ve la sombra de la nube sobre ese plano, y la lectura da la inercia proyectada, en puntos y en porcentaje del total. ¿Cuánto vale la inercia en un plano al azar? ¿Con qué dirección de la normal se llega a $78{,}34\,\%$ y por qué ninguna otra pasa de ahí?
>
> Arrastra la nube para girarla (o usa los dos deslizadores de la vista). El disco es el plano de proyección; sus dos deslizadores mueven su normal. A la derecha se ve lo que queda al proyectar. Toca o pasa el ratón por un punto para ver la ciudad. Meta: pasar de 78 %.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#04-lab-1

La nube de **variables** vive en $\mathbb R^{60}$, donde cada indicador estandarizado $z^j$ es un vector de norma 1 con el producto escalar $\frac1n\langle a,b\rangle$: el coseno del ángulo entre dos indicadores es su correlación (cap. 1) y todos caen sobre una esfera. Su ajuste da los mismos valores propios, con ejes unitarios $b_k=Zu_k/\sqrt{\lambda_k}$ para ese producto escalar (el $v_k=b_k/\sqrt n$ del cap. 2 tiene norma euclídea 1) y coordenadas $G_{jk}=\sqrt{\lambda_k}\,u_{jk}$. Las **fórmulas de transición** del cap. 2 ($F_{ik}=\frac{1}{\sqrt{\lambda_k}}\sum_jz_{ij}G_{jk}$) hacen que un indicador quede del lado de las ciudades que lo tienen alto.

*Diagrama: **Qué se calcula con qué.** Las coordenadas de las ciudades son $F=ZU$ (de $60\times3$) y las correlaciones de los indicadores con los ejes son $G=U\Lambda^{1/2}$ (de $15\times3$). La misma $U$ hace los dos trabajos: por eso las dos nubes se leen juntas. Debajo, las filas de La Capital ($7{,}968$; $2{,}078$; $-0{,}348$) y de la canasta ($0{,}950$; $0{,}092$; $0{,}009$).* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#04-diagrama-7))

**Lo que muestra el plano.** El eje 1, que guarda el $56{,}36\,\%$, ordena las ciudades de las más desarrolladas (a la derecha: La Capital en $7{,}968$, Vista Hermosa en $7{,}042$) a las menos (a la izquierda: las del Norte, con promedio $-1{,}726$ en el eje 1). El eje 2, que guarda el $21{,}98\,\%$, las ordena del clima cálido y seco (arriba: Dunas en $3{,}128$) al fresco y lluvioso (abajo: Ventisca en $-2{,}401$). Los centros de gravedad de las regiones son Norte $(-1{,}726;\ 1{,}718)$, Centro $(1{,}195;\ 0{,}338)$ y Sur $(0{,}531;\ -2{,}056)$: el clima las separa de arriba abajo y el desarrollo las separa menos. Es la **geografía del país**, recuperada sin que el análisis supiera dónde estaban las ciudades: la coordenada $y$ (de sur a norte) tiene correlación $0{,}880$ con el eje 2.

*Diagrama: **El primer plano principal de las 60 ciudades.** El eje 1 (desarrollo, $56{,}4\,\%$) en el horizontal y el eje 2 (clima, $22{,}0\,\%$) en el vertical, con las ciudades coloreadas por región (Norte rojo, Centro azul, Sur verde) y el centro de gravedad de cada región. A la derecha, la inercia del plano y su peor caso: Valle Sereno, una ciudad cercana al promedio, queda casi en el origen y su posición dice muy poco.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#04-diagrama-3))

## Propiedades estadísticas: valores propios, varianza explicada y correlaciones con los ejes

> **Imagínalo así.** Un jurado de quince jueces repite opiniones. El ACP fabrica jurados nuevos, cada uno una mezcla de los quince, que **no se repiten entre sí** (sus notas no están correlacionadas) y van de mayor a menor capacidad de distinguir a los concursantes: esa capacidad es el valor propio.

La **componente principal** (*principal component*) $k$ es la variable nueva $C_k=Zu_k\in\mathbb R^n$, la lista de las coordenadas $F_{1k},\dots,F_{nk}$ de las 60 ciudades en el eje $k$. Sus propiedades se demuestran en pocas líneas.

**Proposición 4.2** (la varianza de una componente es su valor propio). Las componentes $C_k=Zu_k$ tienen media 0 y covarianzas

$$
\frac1n\,C_k^\top C_l=u_k^\top R\,u_l=\lambda_k\,\delta_{kl},\tag{4.2}
$$

es decir, $\operatorname{Var}(C_k)=\lambda_k$ y componentes distintas no están correlacionadas. La suma de las varianzas de las $p$ componentes es $\sum_k\lambda_k=\operatorname{tr}R=p$: la varianza total de los indicadores estandarizados, que es la inercia de la nube.

**Demostración · [Proposición 4.2](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#mv04-prop-varianza).** La media de $C_k$ es $\frac1n\mathbf 1^\top Zu_k=0$ porque las columnas de $Z$ tienen media 0. El producto $\frac1nC_k^\top C_l=\frac1nu_k^\top Z^\top Zu_l=u_k^\top Ru_l$. Como $Ru_l=\lambda_lu_l$ y los vectores propios de una matriz simétrica son ortonormales, $u_k^\top Ru_l=\lambda_lu_k^\top u_l=\lambda_l\delta_{kl}$. La traza de $R$ es la suma de sus valores propios (es invariante por el cambio de base ortonormal $R=U\Lambda U^\top$, porque $\operatorname{tr}(U\Lambda U^\top)=\operatorname{tr}(\Lambda U^\top U)$) y, por ser $R$ una matriz de correlaciones, cada entrada diagonal vale 1, luego $\operatorname{tr}R=p$. $\blacksquare$

∎

Por eso la «varianza explicada» de un eje es $\lambda_k/p$. Con las ciudades, los valores propios son $8{,}4533$; $3{,}2971$; $1{,}2849$; $0{,}5820$; $0{,}2919$; … (suman $15$), los porcentajes $56{,}36$; $21{,}98$; $8{,}57$; $3{,}88$; $1{,}95\,\%$ y los acumulados $56{,}36$; $78{,}34$; $86{,}90$; $90{,}78\,\%$. `scikit-learn` divide entre $n-1$: su `explained_variance_` da $8{,}5966=8{,}4533\cdot60/59$, con los mismos porcentajes. El significado de una componente se lee en su correlación con cada indicador.

**Proposición 4.3** (la correlación de un indicador con un eje). En el ACP normado, la correlación entre el indicador $j$ y la componente $k$ es

$$
\operatorname{corr}(z^j,C_k)=\sqrt{\lambda_k}\;u_{jk}=G_{jk}.\tag{4.3}
$$

**Demostración · [Proposición 4.3](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#mv04-prop-correlacion).** Los dos tienen media 0, de modo que la correlación es la covarianza dividida por las desviaciones. $\operatorname{Var}(z^j)=1$ porque el indicador está reducido y $\operatorname{Var}(C_k)=\lambda_k$ por [(4.2)](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#eq:mv04-var). La covarianza es $\frac1n(z^j)^\top C_k=\frac1n(z^j)^\top Zu_k=\bigl(\tfrac1nZ^\top Zu_k\bigr)_j=(Ru_k)_j=\lambda_ku_{jk}$. Entonces $\operatorname{corr}=\lambda_ku_{jk}/(1\cdot\sqrt{\lambda_k})=\sqrt{\lambda_k}\,u_{jk}$. $\blacksquare$

∎

La tabla de correlaciones de los indicadores con los tres primeros ejes (desarrollo, clima y movilidad, como se verá) cuenta la historia de cada uno.

| indicador | eje 1 | eje 2 | eje 3 |
|---|---|---|---|
| canasta | $0{,}950$ | $0{,}092$ | $0{,}009$ |
| informal | $-0{,}930$ | $0{,}117$ | $-0{,}105$ |
| médicos | $0{,}920$ | $0{,}233$ | $-0{,}008$ |
| ingreso | $0{,}911$ | $0{,}167$ | $0{,}075$ |
| alquiler | $0{,}907$ | $0{,}223$ | $-0{,}039$ |
| desempleo | $-0{,}899$ | $-0{,}054$ | $0{,}022$ |
| temperatura | $-0{,}190$ | $0{,}951$ | $0{,}041$ |
| sol | $-0{,}136$ | $0{,}939$ | $0{,}139$ |
| lluvia | $0{,}249$ | $-0{,}936$ | $-0{,}027$ |
| mortalidad | $-0{,}799$ | $0{,}449$ | $-0{,}068$ |
| ciclovía | $0{,}212$ | $0{,}003$ | $0{,}914$ |
| viaje | $0{,}614$ | $0{,}240$ | $-0{,}619$ |

El eje 1 es el **desarrollo**: canasta, médicos, ingreso, alquiler y esperanza de vida ($0{,}901$) suben juntos; informalidad, desempleo y mortalidad infantil bajan. El eje 2 es el **clima**: temperatura y sol de un lado, lluvia del otro, y la mortalidad asoma ($0{,}449$): las ciudades cálidas y secas del Norte tienen más mortalidad que las frescas del Sur. El eje 3 ($8{,}57\,\%$) es la **movilidad**: ciclovía ($0{,}914$) contra tiempo de viaje ($-0{,}619$).

*Diagrama: **Con o sin reducir.** Los pesos de los 15 indicadores en el primer eje con dos análisis. Sobre covarianzas (sin reducir) la lluvia pesa $0{,}780$ y el sol $-0{,}626$, y el resto casi cero; el eje 1 se lleva el $57{,}20\,\%$. Sobre correlaciones (reducido) ningún peso pasa de $0{,}33$ y el eje 1 es el desarrollo, con $56{,}36\,\%$.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#04-diagrama-10))

**Con o sin reducir.** El ACP se puede hacer sobre las **covarianzas** $S=Y^\top Y/n$ (solo centrada) o sobre las **correlaciones** $R$ (centrada y reducida). Con las unidades originales no se parecen: la lluvia (milímetros al año) tiene varianza $346\,434$, el ingreso $300\,379$ y el sol $233\,289$, mientras la canasta tiene $9\,664$ y el pasaje $0{,}05$. El eje 1 sin reducir guarda el $57{,}20\,\%$ pero es casi la lluvia (peso $0{,}780$) con el sol ($-0{,}626$): el análisis descubrió qué indicador tiene las unidades más grandes, no qué distingue a las ciudades. Con la lluvia en metros, el primer eje pasa a ser el ingreso ($0{,}887$). Reducir hace que el resultado no dependa de las unidades (la correlación no cambia al cambiar de escala, [cap. 3](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html)); si los indicadores ya comparten unidades (precios en pesos, notas de 0 a 5), no reducir conserva las diferencias de varianza.

> **Laboratorio interactivo: Con o sin reducir: haz el análisis sobre covarianzas y sobre correlaciones y mira cómo el indicador de mayor escala se adueña del primer eje**
>
> Eliges el análisis (covarianzas o correlaciones), un indicador y un cambio de unidad (de $10^{-3}$ a $10^{3}$, por ejemplo de milímetros a metros). A la izquierda se ven los pesos de los 15 indicadores en el primer eje; a la derecha, el primer plano de las ciudades. Antes de cambiar nada, apuesta qué indicador domina el eje sin reducir y comprueba. ¿Qué le pasa al análisis sobre correlaciones al multiplicar el ingreso por 1 000? ¿Y al análisis sobre covarianzas?
>
> A la izquierda, el peso de cada indicador en el primer eje (el vector propio). A la derecha, el primer plano. Cambia la unidad de un indicador (de milímetros a metros, de pesos a miles de pesos) y mira qué análisis se entera. Casi todos los indicadores se miden en unidades distintas: reducir es la forma de no depender de ellas.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#04-lab-5

## Auxiliares para la interpretación: contribuciones, cosenos cuadrados y el círculo de correlaciones

> **Imagínalo así.** De la sombra de una escultura caben dos preguntas: qué partes la **forman** (las que más se alejan del centro) y qué partes se ven **fielmente** en ella (las casi paralelas a la pared). Una pieza puede aportar mucho a la forma y otra, de canto, dejar una sombra que engaña.

Los dos auxiliares de las ciudades vienen del cap. 2: la **contribución** de la ciudad $i$ al eje $k$, $\mathrm{CTR}_{ik}=F_{ik}^2/(n\lambda_k)$, suma $100\,\%$ sobre las ciudades y dice **cuánto construye** esa ciudad el eje; la **calidad de representación** (*squared cosine*), $\cos^2_{ik}=F_{ik}^2/\|z_i\|^2$, suma 1 sobre los ejes (por Pitágoras, $\|z_i\|^2=\sum_kF_{ik}^2$) y dice **cuánto de la ciudad** cae sobre el eje; en el plano, suma los dos primeros.

*Diagrama: **Contribución y calidad.** A la izquierda, las ocho ciudades que más construyen el eje 1: La Capital ($12{,}52\,\%$), Vista Hermosa ($9{,}78$), Los Cactus ($7{,}45$), Lago Hondo ($7{,}16$), Sauces ($5{,}68$). A la derecha, la calidad en el plano de cuatro ciudades: Dunas $0{,}971$, La Capital $0{,}903$, Ventisca $0{,}810$ y Valle Sereno $0{,}156$.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#04-diagrama-6))

**Con las ciudades.** La Capital sola construye el $12{,}52\,\%$ del eje 1 con $1/60=1{,}67\,\%$ de las ciudades, y cuatro (La Capital, Vista Hermosa, Los Cactus y Lago Hondo) hacen más de un tercio. El eje 3 lo construye en un $25{,}04\,\%$ una sola ciudad, Las Torres, con la mayor ciclovía por habitante ($54{,}8$ km por 100 000, contra $12{,}05$ de media): sin ella, ese eje no tendría esa forma. En calidad, La Capital se ve bien ($0{,}903$) y Valle Sereno no ($0{,}156$): está cerca del promedio (distancia al cuadrado $3{,}06$, contra $15$ de media) y lo poco que se aparta no cae en el plano. La regla: **una proximidad en el plano solo es real entre ciudades bien representadas**.

Para los **indicadores** valen las mismas ideas, con una simplificación: la contribución de la variable $j$ al eje $k$ es $u_{jk}^2$ (suman 1) y la calidad es $G_{jk}^2$. El **círculo de correlaciones** (*correlation circle*) dibuja cada indicador como la flecha $(G_{j1},G_{j2})$. Que las flechas no se salgan del círculo de radio 1 se demuestra con la descomposición espectral.

**Proposición 4.4** (los indicadores caen dentro del círculo unidad). Para cada indicador $j$, $\sum_{k=1}^pG_{jk}^2=1$. En consecuencia $G_{j1}^2+G_{j2}^2\le1$, la flecha del indicador queda dentro del círculo de radio 1 y su longitud al cuadrado es la calidad de $j$ en el plano.

**Demostración · [Proposición 4.4](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#mv04-prop-circulo).** Con $R=U\Lambda U^\top$, la entrada diagonal es $R_{jj}=\sum_k\lambda_ku_{jk}^2=\sum_kG_{jk}^2$. Pero $R_{jj}=1$ (es la varianza del indicador reducido), así que la suma vale 1. Con todos los sumandos no negativos, los dos primeros suman a lo más 1. Geométricamente: $z^j$ tiene norma 1 y los $G_{jk}$ son sus coordenadas respecto de los $v_k$ ortonormales. $\blacksquare$

∎

Una flecha que toca el círculo está **bien representada**: su indicador casi vive en el plano. Una flecha corta está mal representada, y lo que parece verse en ella puede engañar. De la misma identidad, la correlación entre dos indicadores es $r_{jj'}=\sum_kG_{jk}G_{j'k}$ sobre **todos** los ejes, y el plano solo da los dos primeros términos. Con temperatura y lluvia, el plano da $(-0{,}190)(0{,}249)+(0{,}951)(-0{,}936)=-0{,}937$, muy cerca de la correlación verdadera, $-0{,}924$. Con viaje y ciclovía, el plano da $+0{,}131$ y la correlación verdadera es $-0{,}296$: tienen signos distintos, porque ambas son flechas cortas y casi toda su relación vive en el eje 3. De ahí la regla: ángulos agudos, rectos y opuestos significan correlación positiva, nula y negativa **solo si las flechas son largas**.

*Diagrama: **El círculo de correlaciones del plano 1-2.** Temperatura, sol y lluvia (clima) apuntan arriba y abajo, sobre el eje 2; canasta, ingreso, médicos, esperanza, alquiler, público y pasaje, a la derecha, y desempleo, informal y mortalidad, a la izquierda, sobre el eje 1. Ciclovía y viaje son cortas: las arma el eje 3, y en este plano no se pueden leer.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#04-diagrama-4))

> **Laboratorio interactivo: El círculo de correlaciones: activa y desactiva indicadores y mira cómo se reacomodan las flechas**
>
> Quince casillas, una por indicador. Los activos construyen los ejes, que se recalculan en vivo; los apagados no participan, pero se proyectan sobre los ejes nuevos con una flecha punteada. ¿Qué pasa con el eje 2 cuando se apaga el clima? ¿Qué eje pasa a ser el primero con solo el clima activo? ¿Cuánto cambian las flechas del desarrollo al quitar el transporte?
>
> Cada casilla activa o desactiva un indicador. Los activos construyen los ejes y se recalculan; los apagados no participan, pero se proyectan sobre los ejes nuevos (flecha punteada). Prueba: apaga los tres del clima y mira qué pasa con el eje 2.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#04-lab-2

## Selección del número de componentes: el codo, Kaiser y el análisis paralelo

> **Imagínalo así.** De un examen de quince preguntas, las tres primeras dicen casi todo del estudiante y las demás repiten o miden ruido. Para decidir hasta dónde leer hay reglas de distinto rigor: parar donde el interés cae (el codo), cuando una pregunta dice menos que una promedio (Kaiser), o cuando no supera a un examen contestado al azar. La última es la más honesta.

Cuántos ejes conservar no lo decide el cálculo. Hay varias reglas, que no siempre coinciden.

- **El codo** (*scree plot*): se dibujan los valores propios y se conserva hasta donde la curva se dobla. Es subjetivo: las diferencias entre valores consecutivos son $5{,}16;\ 2{,}01;\ 0{,}70;\ 0{,}29$ y el doblez puede verse tras el eje 2 o el 3.
- **Kaiser** (*Kaiser criterion*): se conservan los ejes con $\lambda_k>1$, los que explican más que un indicador estandarizado solo. Da 3 ejes ($1{,}2849>1>0{,}5820$) y tiene mala fama: con muchos indicadores conserva demasiados.
- **El 80 % acumulado**: con las ciudades, 3 ejes llegan a $86{,}90\,\%$ (con 2, $78{,}34\,\%$).
- **La barra rota** (*broken stick*): si $p$ se partiera al azar en $p$ trozos, el $k$-ésimo mayor tendría de media $b_k=\sum_{i=k}^p1/i$, que con $p=15$ da $3{,}318;\ 2{,}318;\ 1{,}818;\dots$: el segundo valor propio ($3{,}297$) la supera y el tercero ($1{,}285$) no: 2 ejes.
- **El análisis paralelo** (*parallel analysis*, de Horn, 1965): se simulan muchas tablas del mismo tamaño ($60\times15$) **sin estructura**, se calculan sus valores propios y se conservan los ejes cuyo valor propio supera el del azar (la media o el percentil 95). Hace falta porque, aunque nada se relacione, una $R$ muestral de 60 observaciones tiene valores propios mayores que 1.

*Diagrama: **El codo y las reglas.** Los ocho primeros valores propios (barras) con la línea de Kaiser en 1, la media y el percentil 95 de los valores propios de 100 tablas al azar y la barra rota. El valor propio 2 pasa todas las reglas; el 3 ($1{,}285$) pasa Kaiser pero queda debajo del azar ($1{,}549$ de media, $1{,}682$ el percentil 95). A la derecha, el veredicto de cada regla.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#04-diagrama-5))

*Diagrama: **El análisis paralelo paso a paso.** Se simulan tablas sin estructura, se calculan sus valores propios, se resumen con la media o el percentil 95 y se comparan con los de las ciudades. A la derecha, los cuatro primeros ejes: solo los dos primeros superan al azar.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#04-diagrama-11))

Con 100 tablas normales de $60\times15$ y la semilla 2026 de NumPy, los valores propios medios del azar son $1{,}960$; $1{,}720$; $1{,}549$; $1{,}387$ y el percentil 95, $2{,}192$; $1{,}892$; $1{,}682$; $1{,}474$ (el laboratorio usa su propio generador y da valores muy parecidos). El tercer valor propio de las ciudades ($1{,}285$) no los supera: el análisis paralelo conserva **2 ejes**. El resumen honesto: **el plano 1-2 es la imagen principal; el eje 3 (movilidad) tiene una lectura clara pero lo construyen pocas ciudades** (Las Torres sola, un cuarto), y conviene tratarlo con cautela. Los programas hacen el análisis paralelo con `psych::fa.parallel` en R y, en Python, con un bucle de pocas líneas como el del laboratorio.

> **Laboratorio interactivo: El análisis paralelo: compara los valores propios de las ciudades con los de cien tablas al azar del mismo tamaño y mira cuántos componentes quedan por encima**
>
> Apuestas primero cuántos componentes valen la pena; después se simulan $B$ tablas de $60\times15$ con la semilla 2026 (normales independientes, o las mismas columnas con cada una barajada por separado, que conserva las distribuciones y rompe las relaciones) y se dibuja el codo de las ciudades junto a la media y el percentil 95 del azar. ¿Cambia la respuesta con $B=20$ o $B=300$? ¿Y al barajar columnas en lugar de simular normales?
>
> Primero apuesta con el deslizador cuántos componentes valen la pena. Después comprueba: se simulan B tablas del mismo tamaño sin ninguna estructura y se comparan sus valores propios con los de las ciudades. Un componente vale si su valor propio queda por encima del que da el azar.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#04-lab-3

## Variables e individuos suplementarios

> **Imagínalo así.** Llega un concursante tardío: no se reúne de nuevo a los jueces ni se reescriben las reglas; se le aplica el criterio ya fijado y se mira dónde queda.

Un **individuo suplementario** (*supplementary individual*) es una fila que no participa en el cálculo de los ejes pero se proyecta sobre ellos: una ciudad nueva, una ciudad de otro año, el promedio de una región. Se estandariza con la media y la desviación de las **60 activas** y se multiplica por los ejes ya calculados:

$$
F_k(z)=\sum_{j=1}^pz_j\,u_{jk},\qquad z_j=\frac{x_j-\bar x_j}{s_j},\tag{4.4}
$$

sin recalcular nada: no cambia los valores propios ni las contribuciones de nadie. Su calidad es $\cos^2=\sum_{k\le2}F_k(z)^2/\|z\|^2$.

*Diagrama: **Una ciudad suplementaria.** Cuatro pasos para ubicar a Nueva Esperanza: sus 15 indicadores, la estandarización con las medias y desviaciones de las 60 activas, la proyección sobre los ejes ya calculados y la lectura de la posición. Cae en $(2{,}558;\ 0{,}652)$, cerca de Tres Ríos, con calidad $0{,}882$ en el plano.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#04-diagrama-8))

**Con Nueva Esperanza.** Una ciudad fuera de la tabla, con 21,0 °C, $1\,000$ mm de lluvia, un alquiler de $800$ pesos y un ingreso de $2\,300$, queda estandarizada en $z=(0{,}18;\ -0{,}29;\ 0{,}31;\ \dots)$ y se proyecta en $F=(2{,}558;\ 0{,}652)$, con $\cos^2=0{,}882$ en el plano y $0{,}925$ en los tres ejes: su vecina más próxima es Tres Ríos, a $0{,}27$. Si se **recalcularan** los ejes con las 61 ciudades, los valores propios serían $8{,}4699;\ 3{,}2954;\ 1{,}2793$, el plano nuevo formaría con el viejo ángulos de $0{,}10^\circ$ y $0{,}34^\circ$, y la ciudad caería en $(2{,}527;\ 0{,}638)$. Para una ciudad de 60 no hay diferencia práctica; con un caso extremo sí, como muestra el laboratorio.

> **Laboratorio interactivo: Una ciudad suplementaria: agrégala sin recalcular los ejes y mira dónde cae en el plano principal**
>
> Abres los 15 indicadores de una ciudad nueva (empieza en Nueva Esperanza) y cambias los que quieras. Antes de revelar su posición, tocas en el plano dónde crees que caerá; después se muestra, con su calidad $\cos^2$ y sus ciudades vecinas. Con la casilla marcada, los ejes se recalculan con 61 ciudades y se miden los ángulos principales entre el plano viejo y el nuevo. ¿Dónde cae una ciudad «promedio»? ¿Qué pasa con una ciudad extrema al incluirla en el cálculo?
>
> Primero toca el plano donde crees que caerá la ciudad (una cruz marca tu apuesta) y pulsa «Revelar». Después cambia indicadores y mira cómo se mueve. Con la casilla marcada, los ejes se recalculan con 61 ciudades: los círculos huecos son las posiciones de antes.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#04-lab-4

Una **variable suplementaria cuantitativa** (*supplementary variable*) es una columna que no se usó para los ejes: se estandariza, se calcula su correlación con cada componente y se dibuja como una flecha punteada dentro del círculo. La **población** tiene correlación $0{,}643$ con el eje 1 (las ciudades grandes tienden a ser más desarrolladas) y $0{,}279$ con el 2; tener metro (0 o 1), $0{,}466$ con el eje 1; y la coordenada $y$ del mapa, $-0{,}299$ y $0{,}880$: la geografía aparece sin habérsela dado al análisis, la mejor prueba de que el eje 2 es de verdad norte-sur. La coordenada $x$, en cambio, no se relaciona con ninguno ($0{,}055$; $-0{,}086$; $0{,}025$).

## Variables cualitativas suplementarias y los valores test

> **Imagínalo así.** Si 20 de 60 personas son de un barrio y su estatura promedio es algo mayor que la general, puede ser casualidad: veinte personas al azar también se apartan un poco. La pregunta es **cuántas veces** supera lo que se aparta lo que el azar suele apartarse. Ese conteo, en desviaciones típicas, es el valor test.

Una **variable cualitativa suplementaria** (la región, tener metro, ser capital regional) no entra en el ACP, pero cada **modalidad** (*category*) define un grupo de ciudades y se ubica en el **centro de gravedad** de sus ciudades (las cruces de la figura de la sección 2). Falta saber si la modalidad está **de verdad** apartada del origen en un eje o es el tipo de aparte que produce el azar. Para eso sirve el **valor test** (*test value*, `v.test` en FactoMineR).

Si la modalidad tiene $n_c$ ciudades, su coordenada en el eje $k$ es el promedio $\bar F_{k}^{(c)}$ de sus $F_{ik}$. Sin relación con el eje, esas $n_c$ ciudades serían una muestra al azar **sin reposición** de las $n=60$, cuyas coordenadas tienen media 0 y varianza $\lambda_k$ (por [(4.2)](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#eq:mv04-var)). Su promedio tiene media 0 y varianza $\frac{n-n_c}{n-1}\cdot\frac{\lambda_k}{n_c}$ (ejercicio 7) y, para $n_c$ no muy pequeño, es aproximadamente normal. El valor test es el promedio dividido entre esa desviación:

$$
v_k^{(c)}=\frac{\bar F_k^{(c)}}{\sqrt{\dfrac{n-n_c}{n-1}\cdot\dfrac{\lambda_k}{n_c}}}.\tag{4.5}
$$

Bajo la hipótesis nula $v$ es aproximadamente $N(0,1)$ (hipergeométrica y aproximación normal), y $|v|>1{,}96$ marca una modalidad apartada al $5\,\%$. Verificación por simulación, para el Sur y el eje 2: la desviación del promedio de 20 000 muestras de 20 ciudades es $0{,}3360$ y la fórmula da $0{,}3343$.

*Diagrama: **El valor test.** La campana es la distribución del promedio de 20 ciudades al azar en el eje 2, medida en desviaciones. El promedio real de las 20 ciudades del Sur, $-2{,}056$, queda a $-6{,}15$ desviaciones; el del Norte, a $5{,}14$, y el del Centro, a $1{,}01$, dentro de lo normal. A la derecha, la tabla de valores test de las regiones y del metro en los ejes 1 y 2.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#04-diagrama-9))

**Con las ciudades.** En el eje 2 (clima), el Norte tiene valor test $5{,}14$ y el Sur $-6{,}15$: la región se separa claramente en el clima. En el eje 1, el Norte ($-3{,}23$) y el Centro ($2{,}23$) se apartan y el Sur ($0{,}99$) no. Las 9 ciudades **con metro** están lejos en el eje 1 ($3{,}58$) y en el eje 2 ($1{,}90$) no llegan a $1{,}96$; las tres capitales regionales dan $2{,}31$ en el eje 1. Dos advertencias: con muchas modalidades y varios ejes se hacen muchas pruebas a la vez y alguna saldrá significativa por azar (conviene mirar los valores muy grandes, no los que rozan 1,96); y el valor test supone modalidades (*categories*) que no se eligieron mirando los ejes.

### Práctica (en la terminal): Corre el ACP con `sklearn.decomposition.PCA` sobre datos estandarizados y con `FactoMineR::PCA` en R, y compara los valores propios, las coordenadas y las cifras de la ciudad suplementaria

Vas a repetir en Python y en R el análisis del capítulo: valores propios, correlaciones, la contribución de La Capital, Nueva Esperanza como suplementaria y, en R, los valores test de la región. La carpeta `multivariante` la crea el [cap. 1](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html); si llegaste directo, créala así y baja los datos:

```
# Windows
mkdir $HOME\multivariante
cd $HOME\multivariante
python -m venv .venv
.venv\Scripts\activate
pip install numpy scipy pandas matplotlib scikit-learn
curl.exe -O https://aaramirez.github.io/mate-multivariante/datos/ciudades.py

# macOS y Linux
mkdir -p ~/multivariante
cd ~/multivariante
python3 -m venv .venv
source .venv/bin/activate
pip install numpy scipy pandas matplotlib scikit-learn
curl -O https://aaramirez.github.io/mate-multivariante/datos/ciudades.py
```

Si ya la tienes, solo entra en la carpeta con el entorno activado:

```
# Windows
cd $HOME\multivariante
.venv\Scripts\activate

# macOS y Linux
cd ~/multivariante
source .venv/bin/activate
```

1. En Python. Guarda este programa como `acp.py` en la carpeta.

```
"""ACP de las 60 ciudades con scikit-learn: valores propios, plano principal, círculo de correlaciones y una ciudad suplementaria.
Uso: python acp.py   (en la carpeta multivariante, con el entorno activado; escribe acp.png)"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

from ciudades import ciudades, indicadores

df = ciudades()
I = indicadores()
n = len(df)
esc = StandardScaler()                      # centra y reduce con 1/n, la convención del curso
Z = esc.fit_transform(df[I])
pca = PCA().fit(Z)

lam = pca.explained_variance_ * (n - 1) / n   # sklearn divide entre n - 1; el curso, entre n
print("valores propios (curso):    ", np.round(lam[:4], 4))
print("explained_variance_ (n - 1):", np.round(pca.explained_variance_[:4], 4))
print("inercia %:", np.round(100 * pca.explained_variance_ratio_[:4], 2), " acumulado plano 1-2:", round(100 * pca.explained_variance_ratio_[:2].sum(), 2))

F = pca.transform(Z)                          # coordenadas de las ciudades
G = pca.components_.T * np.sqrt(lam)          # correlaciones de los indicadores con los ejes
print("\nlas 5 correlaciones mayores con el eje 1:")
for j in np.argsort(-np.abs(G[:, 0]))[:5]:
    print(f"  {I[j]:12s} {G[j, 0]:7.3f}")
i = df.index[df.ciudad == "La Capital"][0]
print("\nLa Capital: coordenadas", np.round(F[i, :2], 3), " contribución al eje 1: %.2f %%" % (100 * F[i, 0] ** 2 / (n * lam[0])), " cos2 plano: %.3f" % ((F[i, :2] ** 2).sum() / (Z[i] ** 2).sum()))

# ciudad suplementaria: se estandariza con la media y la desviación de las 60 y se proyecta, sin recalcular nada
nueva = pd.DataFrame([[21.0, 1000, 2500, 800, 660, 1.10, 78.0, 3.60, 8.0, 31.0, 20.0, 40.0, 6.5, 2300, 28.0]], columns=I)
fn = pca.transform(esc.transform(nueva))[0]
print("\nNueva Esperanza (suplementaria): plano", np.round(fn[:2], 3))

fig, ejes = plt.subplots(1, 2, figsize=(12, 5.5))
colores = {"Norte": "tab:red", "Centro": "tab:blue", "Sur": "tab:green"}
ax = ejes[0]
ax.scatter(F[:, 0], F[:, 1], c=df.region.map(colores), s=28)
ax.scatter(*fn[:2], c="k", s=90, marker="*")
ax.annotate("Nueva Esperanza", fn[:2], textcoords="offset points", xytext=(6, 6))
ax.annotate("La Capital", F[i, :2], textcoords="offset points", xytext=(-60, 6))
ax.axhline(0, c="gray", lw=0.7)
ax.axvline(0, c="gray", lw=0.7)
ax.set_xlabel(f"Eje 1 ({100 * pca.explained_variance_ratio_[0]:.1f} %)")
ax.set_ylabel(f"Eje 2 ({100 * pca.explained_variance_ratio_[1]:.1f} %)")
ax = ejes[1]
ax.add_patch(plt.Circle((0, 0), 1, fill=False, color="gray"))
for j, nombre in enumerate(I):
    ax.arrow(0, 0, G[j, 0], G[j, 1], head_width=0.02, color="tab:blue", length_includes_head=True)
    ax.annotate(nombre, (G[j, 0], G[j, 1]), fontsize=8)
ax.set_xlim(-1.15, 1.15)
ax.set_ylim(-1.15, 1.15)
ax.set_aspect("equal")
ax.set_xlabel("Eje 1")
ax.set_ylabel("Eje 2")
plt.tight_layout()
plt.savefig("acp.png", dpi=120)
plt.show()
```

```
python acp.py
```

2. En R. Guarda este guion como `acp.R` (en R instalado: `install.packages("FactoMineR")` una vez) y córrelo, o pégalo en [webR](https://webr.r-wasm.org/latest/), el R del navegador, donde `FactoMineR` está disponible.

```
# ACP de las 60 ciudades con FactoMineR: valores propios, correlaciones, contribuciones, ciudad y variable cualitativa suplementarias
library(FactoMineR)
d <- read.csv("https://aaramirez.github.io/mate-multivariante/datos/ciudades.csv", fileEncoding = "UTF-8")
ind <- c("temperatura", "lluvia", "sol", "alquiler", "canasta", "pasaje", "esperanza", "medicos", "mortalidad",
         "viaje", "ciclovia", "publico", "desempleo", "ingreso", "informal")
nueva <- c(21.0, 1000, 2500, 800, 660, 1.10, 78.0, 3.60, 8.0, 31.0, 20.0, 40.0, 6.5, 2300, 28.0)
x <- d[, ind]
rownames(x) <- d$ciudad
x61 <- rbind(x, "Nueva Esperanza" = nueva)
x61$region <- c(d$region, "Centro")          # la columna cualitativa suplementaria (la región de la ciudad nueva no se usa)
res <- PCA(x61, scale.unit = TRUE, ncp = 5, ind.sup = 61, quali.sup = 16, graph = FALSE)
print(round(res$eig[1:4, ], 3))
cat("\nCorrelaciones con el eje 1 (las 5 mayores):\n")
print(round(sort(res$var$coord[, 1], decreasing = TRUE)[1:5], 3))
cat("\nLa Capital: coordenadas", round(res$ind$coord["La Capital", 1:2], 3), " contribución al eje 1:", round(res$ind$contrib["La Capital", 1], 2), "%\n")
cat("Nueva Esperanza (suplementaria):", round(res$ind.sup$coord[1, 1:2], 3), "\n")
cat("\nValores test de la región (ejes 1 y 2):\n")
print(round(res$quali.sup$v.test[, 1:2], 2))
```

```
Rscript acp.R
```

**Qué observar:** que los valores propios coinciden: $8{,}453$; $3{,}297$; $1{,}285$; $0{,}582$, con $56{,}36$ y $21{,}98\,\%$ de inercia; que `scikit-learn` imprime además $8{,}5966=8{,}4533\cdot60/59$ por dividir entre $n-1$, sin cambiar los porcentajes; que La Capital cae en $(7{,}968;\ 2{,}078)$ con $12{,}52\,\%$ del eje 1 y Nueva Esperanza, suplementaria, en $(2{,}558;\ 0{,}652)$, en los dos; y que los valores test de R para la región (Norte $-3{,}23$ y $5{,}14$; Centro $2{,}23$ y $1{,}01$; Sur $0{,}99$ y $-6{,}15$) son los de la figura de la sección anterior. El **signo de un eje** puede salir invertido de una herramienta a otra: $u_k$ y $-u_k$ generan la misma recta y las interpretaciones no cambian.

> **En la práctica.** **Dónde vive el ACP.** `PCA` de `scikit-learn` calcula la SVD de $Z$ (sin formar $R$, por estabilidad); en R, `prcomp` hace lo mismo y `FactoMineR::PCA` añade las ayudas de este capítulo (contribuciones, $\cos^2$, suplementarios, `v.test`), que `factoextra` dibuja. Se usa para comprimir imágenes y reducir la dimensión antes de otro modelo (los *eigenfaces* de reconocimiento de caras son los ejes del ACP de fotos de rostros); en finanzas, tres componentes de la curva de tipos de interés (nivel, pendiente, curvatura) explican casi toda su variación; en genética de poblaciones, los dos primeros ejes del genoma reproducen el mapa geográfico; y en los **índices de calidad de vida** y de desarrollo una sola componente combina los indicadores, como el eje 1 de este capítulo. Dos precauciones: reducir si las unidades difieren y mirar la calidad antes de interpretar una cercanía.

## Ejercicios

**Ejercicio 4.1** ★☆☆. Dos indicadores estandarizados tienen correlación $r=0{,}60$. Halla los valores propios de su matriz de correlaciones, los ejes y el porcentaje de la inercia que guarda el eje 1. ¿Y si $r=-0{,}60$?

**Pista.** El polinomio característico de $\begin{pmatrix}1&r\\r&1\end{pmatrix}$ es $(1-\lambda)^2-r^2$. Para los ejes, resuelve $(R-\lambda I)u=0$.

**Solución.** Los valores propios son $1\pm r=1{,}6$ y $0{,}4$, con ejes $(1,1)/\sqrt2$ y $(1,-1)/\sqrt2$. El eje 1 guarda $1{,}6/2=80\,\%$. Con $r=-0{,}60$ los valores propios son los mismos ($1+|r|$ y $1-|r|$), pero ahora el eje 1 es $(1,-1)/\sqrt2$, la diagonal descendente: los indicadores van en sentido contrario y el «tamaño» es la diferencia.

**Ejercicio 4.2** ★☆☆. La canasta tiene correlaciones $0{,}950$ con el eje 1 y $0{,}092$ con el eje 2. Calcula su calidad de representación en el plano 1-2 y su contribución al eje 1 si $\lambda_1=8{,}4533$. ¿Se puede leer su relación con otros indicadores en el círculo?

**Pista.** La calidad es la suma de los cuadrados de las correlaciones con los ejes del plano; la contribución de la variable es $G_{j1}^2/\lambda_1$.

**Solución.** La calidad es $0{,}950^2+0{,}092^2=0{,}9025+0{,}0085=0{,}911$ (la longitud de su flecha es $0{,}954$). La contribución es $0{,}9025/8{,}4533=10{,}7\,\%$. Sí: la flecha es larga y casi toca el círculo.

**Ejercicio 4.3** ★★☆. Demuestra que las contribuciones de las variables a un eje suman 1, donde la contribución de $j$ al eje $k$ es $G_{jk}^2/\lambda_k$, y que es igual a $u_{jk}^2$. Con $u_1$ de norma 1, ¿qué indicador tiene la mayor contribución al eje 1 de las ciudades?

**Pista.** Usa $G_{jk}=\sqrt{\lambda_k}u_{jk}$ y que $u_k$ tiene norma 1.

**Solución.** $G_{jk}^2/\lambda_k=\lambda_ku_{jk}^2/\lambda_k=u_{jk}^2$, y $\sum_ju_{jk}^2=\|u_k\|^2=1$. La mayor del eje 1 es la canasta, con $u_{j1}^2=10{,}67\,\%$ (siguen informal, $10{,}22$, y médicos, $10{,}01$): el eje 1 reparte su peso entre ocho o nueve indicadores: es un «índice» y no el reflejo de uno solo.

**Ejercicio 4.4** ★★☆. Valle Sereno tiene coordenadas $(-0{,}526;\ 0{,}448;\ -0{,}260)$ en los tres primeros ejes y $\|z\|^2=3{,}063$. Calcula su $\cos^2$ en el plano 1-2 y en los tres ejes. ¿Qué se puede afirmar de Valle Sereno a partir de su posición en el plano y qué no?

**Pista.** $\cos^2=\sum F_k^2/\|z\|^2$. Compara $\|z\|^2$ con su valor medio, que es 15.

**Solución.** En el plano, $(0{,}2767+0{,}2007)/3{,}063=0{,}156$; en los tres ejes, $(0{,}4774+0{,}0676)/3{,}063=0{,}178$. Es una ciudad cercana al promedio ($\|z\|^2=3{,}06$ contra $15$ de media) y el plano lo muestra: cae casi en el origen. Pero con $\cos^2=0{,}156$, **en qué dirección** cae y **quién** queda a su lado no se puede interpretar: lo poco que se aparta del promedio está casi todo fuera del plano.

**Ejercicio 4.5** ★★☆. Una ciudad suplementaria tiene $\|z\|^2=7{,}898$ y coordenadas $(2{,}558;\ 0{,}652;\ 0{,}582)$. Halla su calidad en el plano y en tres ejes. Si todos sus indicadores valieran exactamente el promedio de las 60 ciudades, ¿dónde caería y qué pasaría con su calidad?

**Pista.** Con todos los $z_j=0$, la fórmula de proyección da cero.

**Solución.** En el plano $(6{,}544+0{,}425)/7{,}898=0{,}882$ y en tres ejes, $(6{,}544+0{,}425+0{,}339)/7{,}898=0{,}925$. Una ciudad exactamente promedio tiene $z=0$ y cae en el origen, con $\|z\|^2=0$: el cociente $\cos^2$ es $0/0$ y no está definido.

**Ejercicio 4.6** ★★★. Sea $D=\operatorname{diag}(d_1,\dots,d_p)$ con $d_j>0$ y $X'=XD$ la tabla con las columnas en otras unidades. Demuestra que (a) la matriz de correlaciones de $X'$ es la de $X$ y por tanto el ACP normado no cambia; (b) la matriz de covarianzas es $S'=DSD$ y sus vectores propios **no** son, en general, $D^{-1}$ por los de $S$. Usa (b) para explicar por qué la lluvia domina el ACP sin reducir.

**Pista.** En (a) escribe $Z'$ en función de $Z$. En (b) calcula $S'(D^{-1}u)$ y mira si es múltiplo de $D^{-1}u$ para $u$ vector propio de $S$.

**Solución.** (a) Las columnas de $X'$ tienen media $d_j\bar x_j$ y desviación $d_js_j$, así que $Z'_{ij}=(d_jx_{ij}-d_j\bar x_j)/(d_js_j)=Z_{ij}$ y $R'=R$. (b) $S'=DSD$. Si $Su=\lambda u$, entonces $S'(D^{-1}u)=DSu=\lambda Du$, que no es múltiplo de $D^{-1}u$ salvo que $D^2$ sea múltiplo de la identidad: multiplicar por escalas distintas **no es** una rotación y los ejes cambian. En milímetros la varianza de la lluvia es $346\,434$, mucho mayor que las demás, y el eje de mayor varianza se orienta hacia ella; en metros, $d=10^{-3}$ la deja en $0{,}35$ y el primer eje es otro.

**Ejercicio 4.7** ★★★. Demuestra que si se eligen $m$ elementos al azar sin reposición de una lista de $n$ números $a_1,\dots,a_n$ de media 0 y varianza $\sigma^2=\frac1n\sum a_i^2$, su promedio tiene varianza $\dfrac{n-m}{n-1}\dfrac{\sigma^2}{m}$. Con ello justifica el denominador del valor test de [(4.5)](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#eq:mv04-vtest).

**Pista.** Con indicadores $I_i$ de que el elemento $i$ está en la muestra, el promedio es $\frac1m\sum_iI_ia_i$. Calcula $E(I_i)$, $\operatorname{Var}(I_i)$ y $\operatorname{Cov}(I_i,I_{i'})$ y usa $\sum a_i=0$.

**Solución.** $E(I_i)=m/n$, $\operatorname{Var}(I_i)=\frac mn(1-\frac mn)$ y, para $i\ne i'$, $\operatorname{Cov}(I_i,I_{i'})=-\frac{m(n-m)}{n^2(n-1)}$. Como $\sum_{i\ne i'}a_ia_{i'}=(\sum a_i)^2-\sum a_i^2=-n\sigma^2$, $\operatorname{Var}(\sum I_ia_i)=\frac{m(n-m)}{n^2}n\sigma^2+\frac{m(n-m)}{n^2(n-1)}n\sigma^2=\frac{m(n-m)}{n-1}\sigma^2$. Al dividir entre $m^2$ queda $\frac{n-m}{n-1}\frac{\sigma^2}m$. Con $a_i=F_{ik}$ y $\sigma^2=\lambda_k$ es el denominador de [(4.5)](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#eq:mv04-vtest). (El factor $\frac{n-m}{n-1}$ vale 0 si $m=n$: el promedio de todos es 0.)

## Con la IA

### Prompt para la IA: Interpreta mi ACP

```
Te paso las coordenadas de mis individuos, las correlaciones de mis variables con los dos primeros ejes, los valores propios y si centré y reduje. Dime, en orden: si tiene sentido no reducir con esas unidades; cuántos ejes conservarías con el codo, Kaiser y el análisis paralelo y por qué discrepan; qué nombre le pondrías a cada eje con las correlaciones mayores de 0,7; qué individuos construyen cada eje y cuáles se ven mal en el plano (calidad menor de 0,5); y qué variable extra proyectarías como suplementaria para comprobar mi lectura.
```

## La idea clave

El ACP busca la dirección de mayor inercia proyectada y después la mejor perpendicular, y así sucesivamente: Pearson lo ve como la recta más cercana y Hotelling como la variable de mayor varianza, y por Pitágoras es lo mismo. Los ejes son los vectores propios de $R$; la varianza de la componente $k$ es $\lambda_k$ y suman $p$; la correlación del indicador $j$ con el eje $k$ es $\sqrt{\lambda_k}u_{jk}$, y por eso las flechas del círculo no salen de él. Con las ciudades, el plano 1-2 guarda el $78{,}34\,\%$: desarrollo y clima. El número de ejes lo decide un criterio contra el azar (análisis paralelo: 2; Kaiser: 3); lo mal representado no se interpreta (Valle Sereno, $\cos^2=0{,}156$); y lo que no participó se proyecta sin recalcular (Nueva Esperanza) y se juzga con el valor test (Sur: $-6{,}15$ en el eje 2).

*Las componentes principales son los ejes de inercia máxima de la nube, y sus valores propios dicen cuánta inercia guarda cada uno.*

## Pruébate

### Pruébate

- **¿Por qué minimizar la distancia de los puntos al eje es lo mismo que maximizar la varianza proyectada?**
  Respuesta: Porque la inercia total es fija y se parte, por Pitágoras, en la parte proyectada sobre el eje y la que queda afuera: lo que sube una baja la otra.
- **¿Cuánto suman los valores propios del ACP normado y por qué?**
  Respuesta: Suman $p=15$, la traza de $R$, porque cada indicador reducido tiene varianza 1.
- **¿Por qué las flechas del círculo de correlaciones no se salen del círculo?**
  Respuesta: Porque $\sum_kG_{jk}^2=R_{jj}=1$ sobre todos los ejes, y en el plano solo se suman dos sumandos no negativos.
- **¿Cuándo se puede leer la correlación entre dos indicadores por el ángulo de sus flechas?**
  Respuesta: Cuando las dos flechas son largas, es decir, están bien representadas en el plano; si una es corta, el plano puede dar hasta el signo contrario (viaje y ciclovía).
- **¿Por qué el análisis paralelo conserva 2 ejes si Kaiser conserva 3?**
  Respuesta: Porque $\lambda_3=1{,}285$ supera 1 pero no supera lo que da una tabla de puro ruido del mismo tamaño ($1{,}549$ de media).

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es un *biplot* y en qué se diferencia del plano de ciudades más el círculo de correlaciones dibujados por separado?
   Pista: busca «biplot Gabriel 1971 PCA».
2. ¿Cómo se hace un ACP cuando faltan datos en la tabla?
   Pista: busca «missMDA imputePCA regularized iterative PCA».
3. ¿Qué es el ACP con núcleo (*kernel PCA*) y qué problema resuelve que el ACP lineal no?
   Pista: busca «kernel PCA Schölkopf scikit-learn».
4. ¿Cuándo es mejor el análisis de correspondencias o el de correspondencias múltiples (ACM, *multiple correspondence analysis*) que el ACP?
   Pista: lee los caps. 7 y 8 de este curso y busca «correspondence analysis versus PCA categorical».

## Para saber más

### Para saber más

- [Principal component analysis](https://en.wikipedia.org/wiki/Principal_component_analysis) · definición, historia y variantes del ACP, en inglés
- [Scree plot](https://en.wikipedia.org/wiki/Scree_plot) · el codo y las reglas para elegir el número de componentes, en inglés
- [sklearn.decomposition.PCA](https://scikit-learn.org/stable/modules/generated/sklearn.decomposition.PCA.html) · la clase de la práctica, con la nota sobre el divisor n-1
- [FactoMineR](https://cran.r-project.org/package=FactoMineR) · el paquete de R de Husson, Lê y Pagès con PCA, suplementarios y v.test
- [psych](https://cran.r-project.org/package=psych) · el paquete de R con fa.parallel, el análisis paralelo de Horn
- [Karl Pearson](https://en.wikipedia.org/wiki/Karl_Pearson) · su vida y el artículo de 1901 sobre las rectas y planos de mejor ajuste, en inglés
- [Harold Hotelling](https://en.wikipedia.org/wiki/Harold_Hotelling) · su vida y el artículo de 1933 sobre las componentes principales, en inglés
