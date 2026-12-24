---
titulo: "Correlación canónica y escalamiento multidimensional"
curso: "Análisis multivariante"
posicion: "Capítulo 11 de 11"
url: https://aaramirez.github.io/mate-multivariante/11-correlacion-canonica-y-escalamiento.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Correlación canónica y escalamiento multidimensional

*Tres indicadores de clima y tres de salud: ninguna correlación entre un indicador del clima y uno de la salud pasa de $0{,}59$, y sin embargo hay una combinación de los tres del clima y una de los tres de la salud que se correlacionan a $0{,}8052$. La correlación canónica las encuentra con una descomposición en valores singulares. La segunda mitad del capítulo hace lo inverso del mapa: con solo la tabla de distancias por carretera entre 12 ciudades reconstruye el mapa, girado pero fiel, y el capítulo cierra con la idea que une todo el curso: ACP, correspondencias, discriminante, canónica y escalamiento son la misma descomposición con otra métrica y otros pesos.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-multivariante/11-correlacion-canonica-y-escalamiento.html.

El material de Matemática está en proceso de curado: puede tener errores.

Hasta el [cap. 10](https://aaramirez.github.io/mate-multivariante/10-discriminante.html) cada análisis miraba una sola tabla: ciudades en filas, indicadores en columnas, y a veces una columna aparte con la región. Este capítulo hace dos cosas distintas con esa idea. Primero relaciona **dos bloques de columnas** de la misma tabla (clima y salud) y pregunta qué combinación de un bloque se parece más a qué combinación del otro. Después parte de **una tabla que no es de variables sino de distancias** y devuelve el mapa. Las dos preguntas parecen lejanas, y las dos se resuelven con la descomposición en valores singulares (*singular value decomposition*, SVD) del [cap. 2](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html); por eso este capítulo cierra el curso.

**Observación 11.1** (los datos de este capítulo). La primera mitad usa las 60 ciudades del curso con la tabla $Z$ del [cap. 1](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html): los 15 indicadores centrados y reducidos, con pesos $1/n$ y $n=60$. La segunda mitad usa **las 12 ciudades de la tabla de distancias por carretera** (en kilómetros) que ya conoces, con su posición real $(x,y)$ en el mapa solo para comparar al final: el algoritmo nunca la ve. En este capítulo $B$ es la **matriz de Gram** del escalamiento, no la dispersión entre grupos del [cap. 10](https://aaramirez.github.io/mate-multivariante/10-discriminante.html).

## Dos bloques: indicadores de clima e indicadores de salud

> **Imagínalo así.** Dos coros ensayan en salas distintas y cada uno canta con tres voces. Quieres saber qué mezcla de voces del primero va más acompasada con qué mezcla de voces del segundo. Mirar una voz contra otra no basta: cada voz del primer coro suena casi igual que las otras dos del suyo, y lo que importa es la melodía común. La correlación canónica busca esa melodía: una mezcla de cada coro, tal que las dos se muevan juntas lo más posible.

Se parten los indicadores en dos bloques. El **bloque 1**, de $p=3$ columnas, es el clima: temperatura, lluvia y sol. El **bloque 2**, de $q=3$, es la salud: esperanza de vida, médicos y mortalidad infantil. Con $Y_1$ ($n\times p$) y $Y_2$ ($n\times q$) las columnas centradas de cada bloque, las covarianzas son $\Sigma_{11}=Y_1^\top Y_1/n$, $\Sigma_{22}=Y_2^\top Y_2/n$ y la cruzada $\Sigma_{12}=Y_1^\top Y_2/n$ (con $Z$ son correlaciones).

*Diagrama: **El camino de la correlación canónica.** Las 60 ciudades se parten en un bloque de clima y uno de salud; se calculan las covarianzas dentro de cada bloque y entre ellos; se blanquea cada bloque y se forma $K=\Sigma_{11}^{-1/2}\Sigma_{12}\Sigma_{22}^{-1/2}$; la SVD de $K$ da las correlaciones canónicas $0{,}8052$, $0{,}2605$ y $0{,}2395$ y las variables canónicas; los contrastes de Wilks y Bartlett dicen cuántos pares valen.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/11-correlacion-canonica-y-escalamiento.html#11-diagrama-1))

La figura siguiente muestra las tres matrices. Dentro del clima las tres variables se pisan, con correlaciones de $-0{,}924$ (temperatura y lluvia), $0{,}926$ (temperatura y sol) y $-0{,}907$ (lluvia y sol); dentro de la salud, de $0{,}63$ a $0{,}84$ en valor absoluto. Entre los dos bloques ninguna llega a $0{,}6$: la mayor es lluvia con mortalidad infantil, $-0{,}592$.

*Diagrama: **Tres matrices de correlaciones.** Izquierda, dentro del clima; centro, entre clima y salud (ninguna pasa de $0{,}59$); derecha, dentro de la salud. La correlación canónica descuenta la redundancia de cada bloque y llega a $0{,}8052$.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/11-correlacion-canonica-y-escalamiento.html#11-diagrama-2))

La pregunta se escribe así: **hallar $a\in\mathbb R^p$ y $b\in\mathbb R^q$ que maximicen la correlación de $Y_1a$ con $Y_2b$**. Con $q=1$ es la correlación múltiple de una regresión; con $p=q=1$, el valor absoluto de Pearson.

## Correlaciones canónicas y variables canónicas como valores singulares

La correlación entre $U=Y_1a$ y $V=Y_2b$ es $\dfrac{a^\top\Sigma_{12}b}{\sqrt{a^\top\Sigma_{11}a}\,\sqrt{b^\top\Sigma_{22}b}}$, que no cambia si se multiplican $a$ o $b$ por un escalar. Se asume $\Sigma_{11}$ y $\Sigma_{22}$ definidas positivas (columnas sin colinealidad exacta).

**Definición 11.2** (variables y correlaciones canónicas). El primer par de **variables canónicas** (*canonical variates*) $(U_1,V_1)=(Y_1a_1,Y_2b_1)$ maximiza la correlación entre las combinaciones lineales de los dos bloques; esa correlación máxima es $\rho_1$, la primera **correlación canónica** (*canonical correlation*). El segundo par maximiza la correlación entre las combinaciones **incorrelacionadas con $U_1$ y con $V_1$**, y así hasta $\min(p,q)$ pares.

**Teorema 11.3** (la canónica es una SVD). Sea $K=\Sigma_{11}^{-1/2}\Sigma_{12}\Sigma_{22}^{-1/2}=\sum_k\rho_k\,p_kq_k^\top$ su descomposición en valores singulares, $\rho_1\ge\rho_2\ge\dots\ge0$. Entonces las correlaciones canónicas son los $\rho_k$, y los coeficientes son $a_k=\Sigma_{11}^{-1/2}p_k$ y $b_k=\Sigma_{22}^{-1/2}q_k$. Las variables canónicas tienen varianza $1$, $\operatorname{corr}(U_k,V_k)=\rho_k$, y todas las demás correlaciones entre ellas ($U_j$ con $U_k$, $V_j$ con $V_k$, $U_j$ con $V_k$ para $j\neq k$) son $0$.

**Demostración · [Teorema 11.3](https://aaramirez.github.io/mate-multivariante/11-correlacion-canonica-y-escalamiento.html#mv11-svd).** Se cambia de variable: $c=\Sigma_{11}^{1/2}a$ y $d=\Sigma_{22}^{1/2}b$. Entonces $a^\top\Sigma_{11}a=|c|^2$, $b^\top\Sigma_{22}b=|d|^2$ y $a^\top\Sigma_{12}b=c^\top Kd$, de modo que la correlación es $c^\top Kd/(|c|\,|d|)$. Por la SVD, para $|c|=|d|=1$,

$$
c^\top Kd=\sum_k\rho_k\,(c^\top p_k)(q_k^\top d)\le\rho_1\sum_k|c^\top p_k|\,|q_k^\top d|\le\rho_1,
$$

por Cauchy-Schwarz sobre los coeficientes (cada vector tiene norma $1$ en la base ortonormal $p_k$ o $q_k$), con igualdad en $c=p_1$, $d=q_1$. El máximo es $\rho_1$. Para los pares siguientes, que $U$ sea incorrelacionada con $U_1$ es $a^\top\Sigma_{11}a_1=c^\top p_1=0$ y lo mismo para $V$; el mismo argumento sobre el complemento ortogonal da $\rho_2$ en $(p_2,q_2)$, y así sucesivamente. Por último, $\operatorname{cov}(U_j,U_k)=a_j^\top\Sigma_{11}a_k=p_j^\top p_k=\delta_{jk}$, igual para $V$, y $\operatorname{cov}(U_j,V_k)=a_j^\top\Sigma_{12}b_k=p_j^\top Kq_k=\rho_k\delta_{jk}$. $\blacksquare$

∎

Dos consecuencias. Los $\rho_k^2$ son los valores propios de $\Sigma_{11}^{-1}\Sigma_{12}\Sigma_{22}^{-1}\Sigma_{21}$, y como esa matriz cambia por semejanza al mezclar con una matriz invertible las columnas de un bloque, **las correlaciones canónicas no dependen de las unidades ni de cómo se combinen las variables dentro de cada bloque** (ejercicio 3). La otra es geométrica: si $Q_1=Y_1\Sigma_{11}^{-1/2}$ y $Q_2=Y_2\Sigma_{22}^{-1/2}$, sus columnas son ortonormales con el producto interno $\frac1n u^\top v$, y $K=\frac1nQ_1^\top Q_2$; así los $\rho_k$ son los **cosenos de los ángulos principales** (*principal angles*) entre los subespacios generados por las columnas de los dos bloques (el [cap. 5](https://aaramirez.github.io/mate-multivariante/05-componentes-multidimensionales.html) los define y los estudia). Con las ciudades, los tres cosenos que calcula una factorización ortogonal-triangular (*QR factorization*) dan los mismos $0{,}8052$, $0{,}2605$ y $0{,}2395$.

Con los datos de clima y salud las correlaciones canónicas son

$$
\rho_1=0{,}8052,\qquad\rho_2=0{,}2605,\qquad\rho_3=0{,}2395 .\tag{11.1}
$$

Para interpretar $(U_1,V_1)$ se mira con qué variables se correlaciona cada una. $U_1$ pesa $0{,}678$ en la temperatura, $-0{,}598$ en la lluvia y $-0{,}274$ en el sol, y se correlaciona con ellas $0{,}977$, $-0{,}976$ y $0{,}896$: es el eje «caliente y seco». $V_1$ pesa $-0{,}832$ en la esperanza de vida, $1{,}052$ en los médicos y $0{,}681$ en la mortalidad, y se correlaciona $-0{,}613$, $0{,}000$ y $0{,}720$ con ellas: es la «mala salud» (poca esperanza, mucha mortalidad). El clima caliente y seco va con peor salud, y el gráfico lo pone por regiones.

*Diagrama: **El primer par canónico.** Cada punto es una ciudad: abscisa $U_1$ (clima), ordenada $V_1$ (salud). La recta tiene pendiente $\rho_1=0{,}8052$. El Norte, caliente y seco, queda arriba a la derecha; el Sur, abajo a la izquierda. A la derecha, la correlación de cada variable con su variable canónica.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/11-correlacion-canonica-y-escalamiento.html#11-diagrama-3))

Dos advertencias. La primera es que **los coeficientes no son los pesos de una causa**: con variables tan correlacionadas dentro del bloque (clima, $0{,}91$ a $0{,}93$), los coeficientes $a_k$ son inestables y pueden tener signos que sorprenden (la lluvia pesa $-0{,}598$ y el sol $-0{,}274$ aunque temperatura, lluvia y sol se mueven juntos); por eso se interpretan con las **correlaciones** entre cada variable y su variable canónica. La segunda es que el par $(U_1,V_1)$ **mezcla relaciones entre regiones con relaciones dentro de cada una**: la correlación de $U_1$ con $V_1$ dentro de las ciudades del Norte es $0{,}521$, del Centro $0{,}391$ y del Sur $0{,}604$, claramente menor que $0{,}8052$. Parte de la canónica es solo que el Norte es a la vez más caliente y de peor salud que el Sur. Además $U_1$ explica solo el $19{,}3\ \%$ de la varianza de las variables de salud (la media de los $\operatorname{corr}(U_1,\text{salud}_j)^2$): una correlación alta entre las variables canónicas no quiere decir que el clima explique la salud.

> **Laboratorio interactivo: Mueve la correlación entre los dos bloques y mira cómo se alinean las primeras variables canónicas**
>
> Escoges entre dos bloques sintéticos de $2+2$ variables y las ciudades. En los sintéticos, el control mueve la fuerza del factor común y se ve cómo las nubes de $U_1$ y $V_1$ se alinean y cómo sube $\rho_1$. Antes de revelar, apuestas cuánto valdrá $\rho_1$ con 60 casos cuando los bloques no tienen nada en común; al revelar se repite el experimento 200 veces y se ve que no vale $0$.
>
> Sintético: cada variable es ρ por un factor común (con signo + + en el bloque 1 y + − en el 2) más ruido independiente de varianza 1 − ρ². Las variables canónicas son las combinaciones U = a′x y V = b′y que más se correlacionan; la primera correlación canónica es el mayor valor singular de Σ₁₁^(−1/2) Σ₁₂ Σ₂₂^(−1/2). En las ciudades el control de ρ no actúa: clima son temperatura, lluvia y sol; salud son esperanza de vida, médicos y mortalidad infantil.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/11-correlacion-canonica-y-escalamiento.html#11-lab-1

## Pruebas sobre las correlaciones canónicas

Con 60 casos, aun bloques sin relación darían una primera correlación canónica por encima de $0$ (el laboratorio anterior la ve cerca de $0{,}23$), porque $\rho_1$ es el **máximo** sobre todas las combinaciones. Hace falta una prueba. Bajo normalidad, para $H_0:\Sigma_{12}=0$ (todas las $\rho_k=0$), la **lambda de Wilks** es $\Lambda_1=\det(I-KK^\top)=\prod_k(1-\rho_k^2)$, y **Bartlett** dio una aproximación con la $\chi^2$: $-(n-1-\tfrac{p+q+1}{2})\ln\Lambda_1\sim\chi^2_{pq}$ cuando $n$ es grande. Se enuncia aquí sin demostrar: se sigue de la misma distribución de Wilks que usa el MANOVA, que se desarrolla en el [cap. 14 de Modelos lineales](https://aaramirez.github.io/mate-modelos-lineales/14-modelo-lineal-multivariante.html) junto con la $T^2$ de Hotelling.

Las pruebas se hacen **en secuencia**. Después de la primera se quita $\rho_1$ y se pregunta si las que quedan son cero: $\Lambda_k=\prod_{j\ge k}(1-\rho_j^2)$, estadístico $-(n-1-\tfrac{p+q+1}{2})\ln\Lambda_k$ y $(p-k+1)(q-k+1)$ grados de libertad.

| $k$ | $\Lambda_k$ | $\chi^2$ | gl | valor $p$ |
|---|---|---|---|---|
| 1 | $0{,}3090$ | $65{,}18$ | $9$ | $1{,}3\times10^{-10}$ |
| 2 | $0{,}8787$ | $7{,}18$ | $4$ | $0{,}127$ |
| 3 | $0{,}9426$ | $3{,}28$ | $1$ | $0{,}070$ |

*Diagrama: **Las tres correlaciones y sus pruebas.** Izquierda: $\rho_1=0{,}8052$, $\rho_2=0{,}2605$, $\rho_3=0{,}2395$ con sus cuadrados. Derecha: Wilks y Bartlett en secuencia; solo el primer par es significativo.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/11-correlacion-canonica-y-escalamiento.html#11-diagrama-4))

Solo el primer par pasa la prueba: $\chi^2=65{,}18$ con $9$ grados de libertad. Lo que queda ($\rho_2=0{,}26$ y $\rho_3=0{,}24$) es lo que hace esperar el azar con 60 ciudades. Dos precauciones: la aproximación de Bartlett supone normalidad y $n$ grande respecto de $p+q$, y la secuencia es una serie de pruebas dependientes, que no se corrigen por comparaciones múltiples.

## Escalamiento clásico: de las distancias a las coordenadas (Torgerson)

> **Imagínalo así.** Abres un atlas de carreteras y en la última página hay una tabla triangular con la distancia por carretera entre cada par de las 12 ciudades. Nadie dibujó el mapa. Con una regla, un compás y paciencia puedes reconstruirlo: pones dos ciudades a su distancia, la tercera donde se cruzan los dos círculos, y así. El resultado sale con el norte en cualquier parte: la tabla de distancias no sabe dónde está el norte. Torgerson hace lo mismo con álgebra.

Con $n$ objetos y una tabla simétrica $D=(d_{ij})$ de distancias, con ceros en la diagonal, **el escalamiento multidimensional** (*multidimensional scaling*, MDS) busca puntos $x_1,\dots,x_n\in\mathbb R^k$ con $|x_i-x_j|\approx d_{ij}$. El método clásico exige que las distancias sean exactas y da la solución con álgebra lineal. El paso clave es pasar de distancias a productos: con coordenadas centradas, $d_{ij}^2=|x_i|^2+|x_j|^2-2x_i\cdot x_j$ y el último término es un producto interno. El **doble centrado** (*double centering*) lo recupera. Sea $J=I-\frac1n\mathbf 1\mathbf 1^\top$, la matriz que resta la media; $J\mathbf 1=0$.

**Lema 11.4** (el doble centrado da la matriz de Gram). Si $d_{ij}^2=|x_i-x_j|^2$ para puntos $x_i\in\mathbb R^k$ y $X$ es la matriz $n\times k$ con filas $x_i$, entonces $B=-\tfrac12J\,D^{(2)}J=(JX)(JX)^\top$, la matriz de Gram de los puntos centrados. Aquí $D^{(2)}=(d_{ij}^2)$.

**Demostración · [Lema 11.4](https://aaramirez.github.io/mate-multivariante/11-correlacion-canonica-y-escalamiento.html#mv11-doblecentrado).** Con $q_i=|x_i|^2$, $D^{(2)}=q\mathbf 1^\top+\mathbf 1q^\top-2XX^\top$. Como $\mathbf 1^\top J=0$ y $J\mathbf 1=0$, $J(q\mathbf 1^\top)J=(Jq)(\mathbf 1^\top J)=0$ y $J(\mathbf 1q^\top)J=(J\mathbf 1)(q^\top J)=0$. Queda $JD^{(2)}J=-2JXX^\top J$, y $B=JXX^\top J=(JX)(JX)^\top$. $\blacksquare$

∎

**Teorema 11.5** (Torgerson). Una tabla $D$ de distancias viene de puntos de un espacio euclídeo si y solo si $B=-\tfrac12JD^{(2)}J$ es semidefinida positiva. En ese caso, con $B=V\Lambda V^\top$ y $r$ valores propios positivos, la matriz $X=V_r\Lambda_r^{1/2}$ tiene filas centradas con distancias $d_{ij}$, y cualquier otra configuración con las mismas distancias y centrada es $XQ$ con $Q$ ortogonal: la solución es única **salvo giros y reflejos** (y traslación).

**Demostración · [Teorema 11.5](https://aaramirez.github.io/mate-multivariante/11-correlacion-canonica-y-escalamiento.html#mv11-torgerson).** Si $D$ viene de puntos, el lema da $B=(JX)(JX)^\top\succeq0$. Al revés, sea $B\succeq0$ y $X=V_r\Lambda_r^{1/2}$, de modo que $XX^\top=B$. Con $r_i$ la media de la fila $i$ de $D^{(2)}$ y $m$ la media global, $B_{ij}=-\tfrac12(d_{ij}^2-r_i-r_j+m)$; entonces $B_{ii}=r_i-\tfrac m2$ y $B_{ii}+B_{jj}-2B_{ij}=r_i+r_j-m+(d_{ij}^2-r_i-r_j+m)=d_{ij}^2$. Pero $B_{ii}+B_{jj}-2B_{ij}=|x_i-x_j|^2$ para las filas de $X$, de modo que las distancias coinciden. Unicidad: si $Y$ ($n\times r$) es otra configuración centrada con las mismas distancias, el lema da $YY^\top=B=XX^\top$. Como $X$ tiene rango columna completo, $Q=X^+Y$ cumple $XQ=Y$ (las columnas de $Y$ están en el espacio de las de $X$) y $QQ^\top=X^+YY^\top(X^+)^\top=X^+XX^\top(X^+)^\top=I$. $\blacksquare$

∎

*Diagrama: **El camino de Torgerson.** La tabla $D$ se eleva al cuadrado, se hace el doble centrado $B=-\frac12JD^{(2)}J$, se diagonaliza y las coordenadas son vector propio por raíz del valor propio. Con las 12 ciudades por carretera, $B$ tiene $4$ valores propios negativos y dos dimensiones guardan el $88{,}0\ \%$ de la suma de los positivos.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/11-correlacion-canonica-y-escalamiento.html#11-diagrama-5))

*Diagrama: **El doble centrado con tres ciudades.** Con distancias $3$, $4$ y $5$ la matriz de cuadrados se convierte en $B$, cuyas filas suman $0$; sus valores propios $12{,}96$, $3{,}70$ y $0$ dan un triángulo rectángulo, con orientación arbitraria.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/11-correlacion-canonica-y-escalamiento.html#11-diagrama-6))

> **Laboratorio interactivo: Torgerson paso a paso: el doble centrado de la matriz de distancias al cuadrado, sus valores propios y las coordenadas que salen**
>
> Avanzas por los cinco pasos con tres tablas: las 12 ciudades por carretera, las mismas en línea recta y un triángulo de lados 3, 4 y 5. En el paso 4 apuestas qué pasa con los valores propios de $B$ cuando las distancias son rectas, y lo ves.
>
> Los cinco pasos: 1) la tabla D de distancias; 2) cada entrada al cuadrado; 3) el doble centrado B = −½ J D⁽²⁾ J, que resta la media de cada fila y de cada columna y suma la media global; 4) los valores propios de B: los positivos son las dimensiones del mapa, los negativos delatan que las distancias no son euclídeas; 5) las coordenadas, vector propio por raíz de su valor propio. Las ciudades «en línea recta» son las posiciones reales (x, y) del mapa; las de carretera, la tabla del curso.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/11-correlacion-canonica-y-escalamiento.html#11-lab-3

Con las **distancias por carretera** de las 12 ciudades, $B$ tiene los valores propios

$$
2\,086\,152;\ 540\,434;\ 144\,846;\ 110\,434;\ 70\,494;\ 24\,029;\ 7\,896;\ 0;\ -25\,799;\ -62\,747;\ -106\,216;\ -200\,380 .\tag{11.2}
$$

Hay **4 valores propios negativos**: las distancias por carretera no son euclídeas (se recorre más que en línea recta: la razón carretera sobre recta va de $1{,}115$ a $1{,}419$ y su media es $1{,}252$), y ningún conjunto de puntos del plano las reproduce exactamente. Con las distancias **en línea recta** entre las mismas ciudades (las reales del mapa) los valores propios son $1\,376\,448$ y $289\,746$ y el resto es $0$: dos dimensiones, ningún negativo. Con valores propios negativos el método clásico conserva los $k$ mayores positivos y el resto es el residuo: dos dimensiones guardan $0{,}8801$ de la suma de los positivos. La suma de los positivos es $2\,984\,285$ y la traza de $B$, con los negativos, $2\,589\,144$ ($=\frac1{2n}\sum_{ij}d_{ij}^2$, ejercicio 7): la «inercia» total del mapa.

*Diagrama: **El mapa reconstruido.** Izquierda, el mapa real, con el norte arriba. Centro, lo que devuelve Torgerson con solo las distancias por carretera: la misma forma, girada. Derecha, después de girar y ajustar el tamaño por $0{,}79$ (el análisis de Procrustes): un error medio de unos $42$ km.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/11-correlacion-canonica-y-escalamiento.html#11-diagrama-7))

El mapa que sale está girado unos $78^\circ$ respecto de la realidad, que es la parte libre del teorema. Para compararlo se **alinea**: se busca el giro (o reflejo) y la traslación que más lo acercan al mapa real, y de ser necesario un factor de escala; con solo giro el error medio es de $101$ km, y con giro y tamaño ($0{,}79$ veces) baja a $42$ km. Lo que queda no se arregla porque las distancias por carretera no son euclídeas.

> **Laboratorio interactivo: Solo con la tabla de distancias por carretera entre ciudades, reconstruye el mapa y mira cómo aparece girado o reflejado**
>
> Con el giro, el reflejo y el tamaño intentas parecerte al mapa real de abajo, antes de revelar el mejor ajuste. Apuestas si el mapa de Torgerson sale con el norte arriba (no sale).
>
> El mapa de arriba usa solo la tabla de 12 × 12 distancias por carretera (km): doble centrado de las distancias al cuadrado y los dos primeros vectores propios de B. Las distancias no cambian al girar ni al reflejar un mapa, así que el algoritmo no puede saber hacia dónde está el norte: el giro y el reflejo son tuyos. El error es la distancia media entre cada ciudad en tu mapa y en la realidad, después de centrar los dos.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/11-correlacion-canonica-y-escalamiento.html#11-lab-2

**Con distancias euclídeas el escalamiento clásico es el análisis de componentes principales (*principal component analysis*, ACP).** Es la conexión que une este capítulo con el [cap. 4](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html).

**Proposición 11.6** (escalamiento clásico y ACP). Sea $Z$ ($n\times p$) centrada y $D$ la tabla de distancias euclídeas entre sus filas. Entonces $B=ZZ^\top$, los valores propios no nulos de $B$ son $n$ veces los del ACP de $Z$ (con pesos $1/n$) y las coordenadas de Torgerson son las componentes principales.

**Demostración · [Proposición 11.6](https://aaramirez.github.io/mate-multivariante/11-correlacion-canonica-y-escalamiento.html#mv11-acp).** Por el lema, $B=(JZ)(JZ)^\top=ZZ^\top$ porque $Z$ ya está centrada. Con la SVD $Z=USV^\top$, $B=US^2U^\top$ y las coordenadas de Torgerson son $US=ZV$, que son las componentes principales. Los valores propios del ACP son los de $Z^\top Z/n$, es decir, $s_k^2/n$; los de $B$ son $s_k^2$. $\blacksquare$

∎

Con las 60 ciudades y los 15 indicadores, los valores propios de $B$ divididos entre $n=60$ son $8{,}4533$, $3{,}2971$ y $1{,}2849$: los del ACP del [cap. 4](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html). El escalamiento clásico es una forma de **calcular el ACP a partir de una tabla de distancias** cuando no existe la tabla de variables.

## Escalamiento métrico y no métrico: el *stress*

Dos preguntas quedan pendientes. ¿Cuántas dimensiones? Y, si las distancias no son euclídeas, ¿conviene el método clásico?

*Diagrama: **Valores propios y dimensiones.** Izquierda, los 12 valores propios de $B$ (millones) con sus 4 negativos. Derecha, el *stress*-1 del mapa según las dimensiones, con el escalamiento clásico y el no métrico.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/11-correlacion-canonica-y-escalamiento.html#11-diagrama-8))

Para medir cuánto se parece el mapa a la tabla hace falta una medida del desajuste. El **escalamiento métrico** (*metric MDS*) minimiza un *stress* bruto $\sum_{i<j}(d_{ij}-\hat d_{ij})^2$ entre las distancias dadas y las del mapa. El **no métrico** (*nonmetric MDS*, de Shepard y Kruskal) solo pide que el mapa respete el **orden** de las distancias: si en la tabla $d_{12}<d_{13}$, en el mapa la distancia de 1 a 2 debe ser menor que la de 1 a 3, aunque los valores cambien. Es lo adecuado cuando la tabla viene de juicios («qué tan parecidas son estas dos marcas») y no de una medida. Sean $\delta_{ij}$ las distancias observadas y $d_{ij}$ las del mapa. Las **disparidades** (*disparities*) $\hat d_{ij}$ son los valores más cercanos a $d_{ij}$ que siguen el mismo orden que $\delta_{ij}$ (una regresión monótona o *isotonic regression*, hecha con el algoritmo de agrupación de adyacentes). El **stress de Kruskal** (*stress-1*) es

$$
\text{stress-1}=\sqrt{\frac{\sum_{i<j}(d_{ij}-\hat d_{ij})^2}{\sum_{i<j}d_{ij}^2}}.\tag{11.3}
$$

Vale $0$ si y solo si el mapa respeta todos los órdenes (sin contar empates) y no depende del tamaño del mapa. No existe una prueba, pero la regla de bolsillo de Kruskal pide menos de $0{,}05$ para un ajuste bueno y menos de $0{,}025$ para uno excelente. Con las 12 ciudades, el mapa de Torgerson en dos dimensiones tiene stress-1 $0{,}0465$ y el no métrico $0{,}0265$; con una dimensión, $0{,}164$ y $0{,}152$; con tres, $0{,}047$ y $0{,}017$. Con dos dimensiones basta.

El stress no tiene fórmula cerrada para su mínimo. Se alterna entre estimar las disparidades con el mapa actual y **mover los puntos** con un **paso de Guttman** (*stress majorization*, SMACOF): $X\leftarrow\frac1nB(X)X$, donde $B(X)$ usa las disparidades en lugar de las distancias observadas. Cada paso no sube el stress. Pero el problema no es convexo.

*Diagrama: **El no métrico por iteraciones.** Configuración, distancias del mapa, disparidades por regresión monótona, stress y paso de Guttman, hasta que deja de bajar. A la derecha, el diagrama de Shepard de los 66 pares con la línea escalonada de las disparidades.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/11-correlacion-canonica-y-escalamiento.html#11-diagrama-9))

**Dónde termina depende de dónde se parte.** Con 40 arranques al azar en el laboratorio (semilla 2026, 300 pasos cada uno), $39$ llegan a $0{,}0265$ y uno se queda en $0{,}347$, un **mínimo local** (*local minimum*); con otro generador (NumPy, 40 semillas) fueron $36$ de $40$ y los atrapados terminaron entre $0{,}117$ y $0{,}336$. Por eso se parte de Torgerson, o se repite desde varios arranques y se guarda el menor stress. Con una sola dimensión el problema es todavía más traicionero, porque los puntos solo pueden pasar uno por encima del otro.

> **Laboratorio interactivo: El *stress* a mano: mueve los puntos del mapa y mira cómo baja el *stress* del escalamiento no métrico, y cómo puedes quedar atrapado en un mínimo local**
>
> Arrastras las 12 ciudades y ves el stress-1 y el diagrama de Shepard cambiar; luego das pasos de Guttman o corres 50. Con «Empezar al azar» y «Otra semilla» ves arranques que no llegan al mismo mínimo; al final apuestas cuántos de 40 llegan.
>
> Arrastra los puntos: el stress-1 de Kruskal compara las distancias del mapa con sus disparidades, que son las distancias del mapa forzadas a seguir el mismo orden que las distancias por carretera (regresión isotónica). Si el mapa respeta el orden de las 66 distancias, el stress es 0. «Paso de Guttman» mueve todos los puntos a la vez hacia donde baja el stress; no hay garantía de llegar al mejor mapa: según el punto de partida, el proceso puede quedar en un mínimo local.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/11-correlacion-canonica-y-escalamiento.html#11-lab-4

## Todo es el mismo ajuste: ACP, correspondencias, canónica y escalamiento

Mirando hacia atrás, cada capítulo reconstruía una tabla $X$ por una de rango menor. El [cap. 2](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html) lo dice en general: dada una tabla $X$ ($n\times p$), una **métrica** $M$ sobre las columnas y **pesos** $D$ sobre las filas, los ejes son los vectores singulares de $D^{1/2}XM^{1/2}$, y el [teorema de Eckart-Young](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html) dice que truncarlos da la mejor aproximación de rango menor en esa métrica. **Lo que cambia entre técnicas es la tabla $X$, la métrica $M$ y los pesos $D$.**

| técnica | tabla $X$ | métrica $M$ | pesos $D$ |
|---|---|---|---|
| [ACP normado](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html) | $Z$ | $I$ | $1/n$ |
| [ACP sin reducir](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html) | $Y$ centrada | $I$ | $1/n$ |
| [correspondencias](https://aaramirez.github.io/mate-multivariante/07-correspondencias-binarias.html) | perfiles de fila menos el medio | $D_c^{-1}$ | $D_r$ |
| [correspondencias múltiples](https://aaramirez.github.io/mate-multivariante/08-correspondencias-multiples.html) | perfiles $z_i/Q$ menos el perfil medio | $D_c^{-1}$ | $1/n$ |
| [discriminante](https://aaramirez.github.io/mate-multivariante/10-discriminante.html) | centros $g_k$ | $W^{-1}$ | $n_k/n$ |
| canónica (aquí) | dos tablas $Y_1$, $Y_2$ | $\Sigma_{11}^{-1}$, $\Sigma_{22}^{-1}$ | $1/n$ |
| escalamiento (aquí) | $JX_0$ (configuración centrada, $B=XX^\top$) | $I$ | $I$ |

Qué aproxima cada una: el ACP, la nube de ciudades; las correspondencias, la distancia $\chi^2$ entre perfiles; el discriminante, la separación entre grupos; la canónica, los cosenos entre los subespacios de los dos bloques; el escalamiento, la matriz de Gram $B$ (sus coordenadas son $\sqrt\lambda\,v$, no los valores propios).

*Diagrama: **Todo es el mismo ajuste.** La tabla de métricas y pesos de cada técnica del curso, como una descomposición en valores singulares. Los conglomerados quedan al lado: usan la misma descomposición de la inercia, pero optimizan una partición.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/11-correlacion-canonica-y-escalamiento.html#11-diagrama-10))

Dos de las filas son un resultado, no una definición, y se demuestran con lo que ya hay. El discriminante es el ACP de los centros porque $B=\sum_kn_k(g_k-g)(g_k-g)^\top=n\,X_g^\top D_gX_g$, con $X_g$ la tabla de los centros menos el centro global y $D_g=\operatorname{diag}(n_k/n)$, y es el ACP de $X_g$ con métrica $W^{-1}$. Con la convención del [cap. 2](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html), sus ejes son los vectores propios de $BW^{-1}$, no de $W^{-1}B$: las coordenadas de los centros coinciden con las del discriminante, y los valores propios salen divididos entre $n$. La relación con la canónica es más fuerte:

**Proposición 11.7** (el discriminante es una correlación canónica). Sea $Y_1=Z$ ($n\times p$) y $Y_2$ la matriz de $K-1$ indicadoras de los grupos (centradas). Entonces las correlaciones canónicas cumplen $\rho_k^2=\lambda_k/(1+\lambda_k)$, con $\lambda_k$ los valores propios de $W^{-1}B$, y las variables canónicas de $Z$ son los ejes discriminantes.

**Demostración · [Proposición 11.7](https://aaramirez.github.io/mate-multivariante/11-correlacion-canonica-y-escalamiento.html#mv11-disc).** Los $\rho_k^2$ son los valores propios de $\Sigma_{11}^{-1}\Sigma_{12}\Sigma_{22}^{-1}\Sigma_{21}$ con $\Sigma_{11}=T/n$. El producto $\Sigma_{12}\Sigma_{22}^{-1}\Sigma_{21}$ es la covarianza de lo que se explica de $Z$ al regresar sobre las indicadoras, que son los centros de cada grupo: es $B/n$. Entonces $\rho_k^2$ son los valores propios de $T^{-1}B$. Como $T=B+W$, $T^{-1}B=(I+W^{-1}B)^{-1}W^{-1}B$, de valores propios $\lambda/(1+\lambda)$. Los vectores son los mismos que los de $W^{-1}B$. $\blacksquare$

∎

Con las tres regiones, $\lambda_1=5{,}6602$ y $\lambda_2=0{,}5838$ dan $\rho_1=0{,}9219$ y $\rho_2=0{,}6071$; con Norte contra Sur, $\lambda_1=9{,}5179$ da $0{,}9513$ (el módulo de la correlación entre $y$ y su mejor combinación lineal de los 15 indicadores, la $R$ de la regresión múltiple). Y la lambda de Wilks del [cap. 10](https://aaramirez.github.io/mate-multivariante/10-discriminante.html) es la misma $\Lambda=\prod(1-\rho_k^2)$ de la sección 3.

Esta mirada ordena el curso. Los [conglomerados del cap. 9](https://aaramirez.github.io/mate-multivariante/09-conglomerados.html) son el **contraste**: usan la misma descomposición de la inercia $T=B+W$, pero no la resuelven con una SVD, sino que buscan una partición que minimice la inercia de dentro, un problema combinatorio. El [análisis factorial del cap. 6](https://aaramirez.github.io/mate-multivariante/06-analisis-factorial.html) también se aparta: es un modelo con una parte común y una específica, que se ajusta con iteraciones, y comparte con el ACP el marco $(R,\,\text{métrica } I)$ pero no la descomposición. Todo lo demás (ACP, correspondencias, discriminante, canónica, escalamiento) es una SVD con la métrica y los pesos adecuados, y los **ángulos principales y subespacios** del [cap. 5](https://aaramirez.github.io/mate-multivariante/05-componentes-multidimensionales.html) miden cuánto cambia el ajuste con los datos.

### Práctica (en la terminal): Con `sklearn.cross_decomposition.CCA` y `sklearn.manifold.MDS`, o con `cancor` y `cmdscale` en R, calcula las correlaciones canónicas y un mapa de escalamiento

Vas a calcular las correlaciones canónicas de clima contra salud (con la SVD a mano y con scikit-learn), las pruebas de Bartlett, el escalamiento de las 12 ciudades por carretera con NumPy y con scikit-learn, y comprobar que el escalamiento clásico con distancias euclídeas reproduce el ACP. Trabaja en la carpeta `multivariante` del [cap. 1](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html), con el entorno activado. Si llegas directo a este capítulo, descarga los datos:

```
# Windows
cd $HOME\multivariante
.venv\Scripts\activate
curl.exe -O https://aaramirez.github.io/mate-multivariante/datos/ciudades.py
curl.exe -O https://aaramirez.github.io/mate-multivariante/datos/ciudades.csv
curl.exe -O https://aaramirez.github.io/mate-multivariante/datos/carreteras.csv

# macOS y Linux
cd ~/multivariante
source .venv/bin/activate
curl -O https://aaramirez.github.io/mate-multivariante/datos/ciudades.py
curl -O https://aaramirez.github.io/mate-multivariante/datos/ciudades.csv
curl -O https://aaramirez.github.io/mate-multivariante/datos/carreteras.csv
```

1. En Python. Guarda este programa como `canonica_escalamiento.py` y córrelo.

```
"""Correlación canónica y escalamiento: clima contra salud en las 60 ciudades y el mapa de las 12 ciudades por carretera (cap. 11).
Uso: python canonica_escalamiento.py   (en la carpeta multivariante, con el entorno activado; escribe canonica_escalamiento.png)"""
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
from sklearn.cross_decomposition import CCA
from sklearn.decomposition import PCA
from sklearn.manifold import MDS

from ciudades import carreteras, ciudades, indicadores

df = ciudades()
I = indicadores()
Z = ((df[I] - df[I].mean()) / df[I].std(ddof=0)).to_numpy()      # centradas y reducidas, pesos 1/n
n = len(Z)
clima = [I.index(v) for v in ("temperatura", "lluvia", "sol")]
salud = [I.index(v) for v in ("esperanza", "medicos", "mortalidad")]
Y1, Y2 = Z[:, clima], Z[:, salud]

def raiz_inv(S):
    w, V = np.linalg.eigh(S)
    return V @ np.diag(w ** -0.5) @ V.T

# 1. Correlaciones canónicas como valores singulares de K = S11^(-1/2) S12 S22^(-1/2)
S11, S22, S12 = Y1.T @ Y1 / n, Y2.T @ Y2 / n, Y1.T @ Y2 / n
K = raiz_inv(S11) @ S12 @ raiz_inv(S22)
rho = np.linalg.svd(K, compute_uv=False)
print("correlaciones canónicas (SVD de K):", np.round(rho, 4))
cca = CCA(n_components=1).fit(Y1, Y2)
u, v = cca.transform(Y1, Y2)
print("scikit-learn CCA, primer par:", round(float(np.corrcoef(u[:, 0], v[:, 0])[0, 1]), 4))

# 2. Pruebas de Bartlett en secuencia
for k in range(3):
    lam = np.prod(1 - rho[k:] ** 2)
    chi = -(n - 1 - (3 + 3 + 1) / 2) * np.log(lam)
    gl = (3 - k) * (3 - k)
    print(f"k = {k + 1}: Lambda = {lam:.4f}  chi2 = {chi:.2f}  gl = {gl}  p = {1 - stats.chi2.cdf(chi, gl):.3g}")

# 3. Escalamiento clásico (Torgerson) de las 12 ciudades por carretera, con NumPy
D = carreteras().to_numpy(dtype=float)
nombres = list(carreteras().index)
J = np.eye(12) - np.ones((12, 12)) / 12
Bm = -0.5 * J @ (D ** 2) @ J
w, V = np.linalg.eigh(Bm)
w, V = w[::-1], V[:, ::-1]
print("valores propios de B:", np.round(w).astype(int))
print("negativos:", int((w < -1e-6).sum()), " dos dimensiones guardan", round(float(w[:2].sum() / w[w > 0].sum()), 4), "de los positivos")
X = V[:, :2] * np.sqrt(w[:2])

# 4. El escalamiento clásico de distancias euclídeas es el ACP
DZ = np.sqrt(((Z[:, None, :] - Z[None, :, :]) ** 2).sum(-1))
JZ = np.eye(n) - np.ones((n, n)) / n
wz = np.sort(np.linalg.eigvalsh(-0.5 * JZ @ (DZ ** 2) @ JZ))[::-1]
print("valores propios de B / n:", np.round(wz[:3] / n, 4))
print("valores propios del ACP :", np.round(PCA().fit(Z).explained_variance_[:3] * (n - 1) / n, 4))

# 5. scikit-learn: escalamiento no métrico sobre la tabla de distancias
def mds(no_metrico):
    try:                                     # scikit-learn 1.8 o posterior
        m = MDS(n_components=2, metric="precomputed", metric_mds=not no_metrico, init="random", n_init=4, random_state=2026)
    except TypeError:                        # versiones anteriores
        m = MDS(n_components=2, dissimilarity="precomputed", metric=not no_metrico, n_init=4, random_state=2026)
    return m.fit_transform(D)

Xnm = mds(True)

fig, ax = plt.subplots(1, 2, figsize=(10, 4.5))
for a, M, t in ((ax[0], X, "Torgerson (clásico)"), (ax[1], Xnm, "no métrico (scikit-learn)")):
    a.scatter(M[:, 0], M[:, 1], s=30)
    for i, nm in enumerate(nombres):
        a.annotate(nm, M[i], fontsize=8, xytext=(4, 3), textcoords="offset points")
    a.set_title(t)
    a.set_aspect("equal")
plt.tight_layout()
plt.savefig("canonica_escalamiento.png", dpi=120)
plt.show()
```

```
python canonica_escalamiento.py
```

2. En R, con `cancor` y `cmdscale`. El guion lee los datos de la web y corre en R instalado o en [webR](https://webr.r-wasm.org/latest/), el R del navegador (el paquete **MASS** está disponible allí). Guárdalo como `canonica_escalamiento.R`.

```
# Correlación canónica y escalamiento con cancor y cmdscale (cap. 11 de Análisis multivariante)
d <- read.csv("https://aaramirez.github.io/mate-multivariante/datos/ciudades.csv")
carr <- read.csv("https://aaramirez.github.io/mate-multivariante/datos/carreteras.csv", row.names = 1)
ind <- names(d)[6:20]                                  # los 15 indicadores
n <- nrow(d)
Z <- scale(d[, ind]) * sqrt(n / (n - 1))               # centradas y reducidas con pesos 1/n

# 1. Correlaciones canónicas: clima (3) contra salud (3)
cc <- cancor(Z[, c("temperatura", "lluvia", "sol")], Z[, c("esperanza", "medicos", "mortalidad")])
print(round(cc$cor, 4))
for (k in 1:3) {                                        # pruebas de Bartlett en secuencia
  lam <- prod(1 - cc$cor[k:3]^2)
  chi <- -(n - 1 - (3 + 3 + 1) / 2) * log(lam)
  gl <- (3 - k + 1)^2
  cat(sprintf("k = %d: Lambda = %.4f  chi2 = %.2f  gl = %d  p = %.3g\n", k, lam, chi, gl, pchisq(chi, gl, lower.tail = FALSE)))
}

# 2. Escalamiento clásico del mapa por carretera y del ACP
D <- as.dist(as.matrix(carr))
m <- cmdscale(D, k = 2, eig = TRUE)
print(round(m$eig))                                     # valores propios de B (con los negativos)
cat("dos dimensiones guardan", round(sum(m$eig[1:2]) / sum(m$eig[m$eig > 0]), 4), "de los positivos\n")
mz <- cmdscale(dist(Z), k = 3, eig = TRUE)
print(round(mz$eig[1:3] / n, 4))                        # son los valores propios del ACP
print(round(prcomp(Z)$sdev[1:3]^2 * (n - 1) / n, 4))

# 3. Escalamiento no métrico (isoMDS de MASS) a partir del clásico
library(MASS)
nm <- isoMDS(D, y = m$points, k = 2, maxit = 500, tol = 1e-7, trace = FALSE)
cat("stress de isoMDS (en %):", round(nm$stress, 2), "\n")
par(mfrow = c(1, 2))
plot(m$points, type = "n", asp = 1, main = "cmdscale (Torgerson)"); text(m$points, labels = rownames(m$points), cex = 0.7)
plot(nm$points, type = "n", asp = 1, main = "isoMDS (no métrico)"); text(nm$points, labels = rownames(m$points), cex = 0.7)
```

```
Rscript canonica_escalamiento.R
```

**Qué observar:** las correlaciones canónicas salen $0{,}8052$, $0{,}2605$ y $0{,}2395$ por la SVD de $K$ (scikit-learn ajusta los pares con un método iterativo; se comprueba solo el primero, que coincide); las pruebas dan $\chi^2=65{,}18$ ($p\approx10^{-10}$), $7{,}18$ y $3{,}28$. Los valores propios de $B$ para las carreteras traen $4$ negativos, y dos dimensiones guardan $0{,}8801$. Los valores propios de $B/n$ de las distancias euclídeas de $Z$ son $8{,}4533$, $3{,}2971$ y $1{,}2849$, iguales a los del ACP. En R, `isoMDS` termina con un stress de $2{,}66\ \%$ (en porcentaje, stress-1 de $0{,}0266$); scikit-learn da un número parecido pero no igual, porque su algoritmo y su normalización son otros. Los mapas salen girados o reflejados según la versión: es lo que dice el teorema de Torgerson.

> **En la práctica.** **Dónde viven la canónica y el escalamiento.** La correlación canónica se usa en neuroimagen (relacionar mediciones de actividad cerebral con tests de conducta) y en el aprendizaje con varias vistas de los mismos datos; en `scikit-learn` están `CCA` y `PLSCanonical`. El escalamiento multidimensional dibuja los mapas perceptuales de marcas en estudios de mercado, las relaciones entre especies en ecología (`metaMDS` del paquete `vegan` en R) y los mapas de proximidad en psicología. Muchos métodos modernos de reducción de dimensiones para visualizar (como `Isomap`, también en scikit-learn) empiezan con el escalamiento clásico de una tabla de distancias.

## Ejercicios

**Ejercicio 11.1** ★☆☆. Con $p=q=1$ (una variable en cada bloque) calcula $K$ y la correlación canónica, y di qué pasa con la correlación múltiple cuando $q=1$ y $p>1$.

**Pista.** Con una sola variable en cada bloque $\Sigma_{11}$ y $\Sigma_{22}$ son números.

**Solución.** $K=\sigma_{12}/\sqrt{\sigma_{11}\sigma_{22}}=r$, el coeficiente de correlación; su único valor singular es $|r|$. Con $q=1$ y $p>1$, $K$ es un vector fila y $\rho_1^2=\Sigma_{21}\Sigma_{11}^{-1}\Sigma_{12}/\sigma_{22}$, que es el $R^2$ de la regresión múltiple de la variable sobre las $p$.

**Ejercicio 11.2** ★☆☆. Con $p=q=2$, $\Sigma_{11}=\Sigma_{22}=I$ y $\Sigma_{12}=\operatorname{diag}(0{,}6;\,0{,}3)$, halla las correlaciones canónicas y la lambda de Wilks $\Lambda_1$.

**Pista.** Con $\Sigma_{11}=\Sigma_{22}=I$, $K=\Sigma_{12}$.

**Solución.** $K=\operatorname{diag}(0{,}6;\,0{,}3)$, así que $\rho_1=0{,}6$ y $\rho_2=0{,}3$, con $U_1,V_1$ la primera variable de cada bloque. $\Lambda_1=(1-0{,}36)(1-0{,}09)=0{,}64\cdot0{,}91=0{,}5824$.

**Ejercicio 11.3** ★★☆. Demuestra que las correlaciones canónicas no cambian si se reemplaza $Y_1$ por $Y_1A$ con $A$ invertible $p\times p$ (y $Y_2$ por $Y_2C$ con $C$ invertible $q\times q$).

**Pista.** Usa que los $\rho_k^2$ son los valores propios de $\Sigma_{11}^{-1}\Sigma_{12}\Sigma_{22}^{-1}\Sigma_{21}$ y escribe cómo cambian las covarianzas.

**Solución.** Las covarianzas pasan a $A^\top\Sigma_{11}A$, $C^\top\Sigma_{22}C$ y $A^\top\Sigma_{12}C$. Al invertir y multiplicar, los factores $A^{-\top}A^\top$ y $C\,C^{-1}$ se cancelan, y la matriz $M=\Sigma_{11}^{-1}\Sigma_{12}\Sigma_{22}^{-1}\Sigma_{21}$ pasa a $A^{-1}MA$: semejante a $M$, con los mismos valores propios y los mismos $\rho_k$. Las variables canónicas tampoco cambian, solo sus coeficientes: $a\mapsto A^{-1}a$.

**Ejercicio 11.4** ★★☆. Con $n=50$, $p=q=2$, $\rho_1=0{,}8$ y $\rho_2=0{,}3$, calcula el estadístico de Bartlett y los grados de libertad de las pruebas $k=1$ y $k=2$.

**Pista.** El factor es $n-1-\tfrac{p+q+1}{2}=46{,}5$.

**Solución.** $\Lambda_1=(1-0{,}64)(1-0{,}09)=0{,}3276$ y $\chi^2=-46{,}5\ln0{,}3276=51{,}89$ con $4$ gl. $\Lambda_2=0{,}91$ y $\chi^2=-46{,}5\ln0{,}91=4{,}39$ con $(2-2+1)^2=1$ gl. El valor crítico de la $\chi^2_1$ es $3{,}84$ al $5\ \%$ y $6{,}63$ al $1\ \%$: la segunda correlación se rechaza al $5\ \%$ y no al $1\ \%$.

**Ejercicio 11.5** ★★☆. Tres ciudades en una carretera recta están en los kilómetros $0$, $1$ y $2$. Con la tabla de distancias $D=\begin{pmatrix}0&1&2\\1&0&1\\2&1&0\end{pmatrix}$ calcula $B$ y sus valores propios, y las coordenadas de Torgerson.

**Pista.** Las medias de las filas de $D^{(2)}$ son $\tfrac53$, $\tfrac23$ y $\tfrac53$, y la media global es $\tfrac43$ (la suma es $12$ entre $9$ celdas).

**Solución.** $B_{ij}=-\tfrac12(d_{ij}^2-r_i-r_j+m)$ da $B=\begin{pmatrix}1&0&-1\\0&0&0\\-1&0&1\end{pmatrix}$, que es $xx^\top$ con $x=(-1,0,1)$, los kilómetros centrados. Los valores propios son $2$, $0$ y $0$: una dimensión. La coordenada es $\sqrt2\,v_1=(-1,0,1)$ (o su opuesto).

**Ejercicio 11.6** ★★☆. Prueba que la tabla con $d_{12}=d_{23}=1$ y $d_{13}=3$ no viene de puntos de ningún espacio euclídeo, calculando un elemento de la diagonal de $B$.

**Pista.** Si $d_{ij}^2=|x_i-x_j|^2$, los $B_{ii}$ son normas al cuadrado.

**Solución.** Las medias de las filas de $D^{(2)}$ son $\tfrac{10}3$, $\tfrac23$ y $\tfrac{10}3$, y la media global $\tfrac{22}9$. $B_{22}=-\tfrac12(0-\tfrac43+\tfrac{22}9)=-\tfrac12\cdot\tfrac{10}9=-\tfrac59<0$, imposible para el cuadrado de una norma. Se ve también porque $d_{13}=3>d_{12}+d_{23}=2$: viola la desigualdad triangular. Los valores propios de $B$ son $4{,}5$, $0$ y $-0{,}833$.

**Ejercicio 11.7** ★★★. Demuestra que $\operatorname{tr}B=\dfrac1{2n}\sum_{i,j}d_{ij}^2$ y comprueba con las tres ciudades de distancias $3$, $4$ y $5$.

**Pista.** $\operatorname{tr}(JMJ)=\operatorname{tr}(JM)$ porque $J^2=J$, y $\operatorname{tr}(JM)=\operatorname{tr}M-\frac1n\mathbf 1^\top M\mathbf 1$.

**Solución.** $\operatorname{tr}B=-\tfrac12\bigl(\operatorname{tr}D^{(2)}-\tfrac1n\mathbf 1^\top D^{(2)}\mathbf 1\bigr)=\tfrac1{2n}\sum_{ij}d_{ij}^2$ porque la traza de $D^{(2)}$ es $0$. Con las tres ciudades, $\sum_{ij}d_{ij}^2=2(9+16+25)=100$ y $\operatorname{tr}B=100/6=16{,}667$, que es $12{,}964+3{,}703$, los dos valores propios positivos.

**Ejercicio 11.8** ★★☆. Con tres pares de distancias observadas $\delta=(1,2,3)$ y distancias del mapa $d=(2,1,3)$, calcula las disparidades $\hat d$ y el stress-1.

**Pista.** Ordena los pares por $\delta$ y haz la regresión monótona de $d$: si un valor es mayor que el siguiente, se promedian.

**Solución.** En el orden de $\delta$, $d=(2,1,3)$. Los dos primeros violan el orden y se agrupan en su promedio, $1{,}5$: $\hat d=(1{,}5;\,1{,}5;\,3)$. Entonces $\text{stress-1}=\sqrt{(0{,}25+0{,}25+0)/(4+1+9)}=\sqrt{0{,}5/14}=0{,}189$. El tercer par no aporta: respeta el orden.

**Ejercicio 11.9** ★★★. Con NumPy, calcula la correlación canónica entre $Z$ (60 ciudades, 15 indicadores) y las dos indicadoras de la región, y comprueba la fórmula de la proposición de la sección 6 con $\lambda_1=5{,}6602$ y $\lambda_2=0{,}5838$.

**Pista.** Usa la SVD de $K$ con $\Sigma_{11}=Z^\top Z/n$ y las indicadoras centradas de Norte y Centro.

**Solución.** La SVD de $K$ da $\rho_1=0{,}9219$ y $\rho_2=0{,}6071$. Los cuadrados $0{,}8499$ y $0{,}3686$ coinciden con $\lambda/(1+\lambda)$: $5{,}6602/6{,}6602=0{,}8499$ y $0{,}5838/1{,}5838=0{,}3686$.

## Con la IA

### Prompt para la IA: Revisa mi análisis de correlación canónica o de escalamiento

```
Te paso mi análisis, sea de correlación canónica entre dos bloques de variables o de escalamiento multidimensional (los datos, cómo armé los bloques o la tabla de distancias, el número de dimensiones o de pares que conservé y cómo lo decidí). Revisa, en orden: para la canónica, si cada bloque está centrado y reducido, si hay colinealidad casi exacta dentro de un bloque que haga inestables los coeficientes, si interpreto con las correlaciones con cada variable y no solo con los coeficientes, si probé los pares en secuencia y cuántos pasan, y si la correlación alta es real o es una mezcla de grupos; para el escalamiento, si la tabla es de distancias o de similitudes y si la convertí bien, si los valores propios negativos son pequeños frente a los positivos, cuántas dimensiones conservo y con qué stress, si partí de varias configuraciones para evitar los mínimos locales, y si estoy interpretando la orientación de los ejes, que no tiene sentido.
```

## La idea clave

Las técnicas multivariantes son variaciones de una sola idea: una descomposición en valores singulares con la métrica y los pesos adecuados. La correlación canónica es la SVD de $\Sigma_{11}^{-1/2}\Sigma_{12}\Sigma_{22}^{-1/2}$, sus valores singulares son las correlaciones y también los cosenos de los ángulos entre los dos subespacios; el discriminante es una canónica con las indicadoras de los grupos. El escalamiento de Torgerson recupera, con el doble centrado, la matriz de Gram de una tabla de distancias, y con distancias euclídeas es el ACP; los valores propios negativos delatan que la tabla no es euclídea, y el no métrico, que solo respeta el orden, pierde la solución cerrada y se vuelve un problema iterativo con mínimos locales.

## Pruébate

### Pruébate

- **¿Qué maximiza la primera correlación canónica?**
  Respuesta: La correlación entre una combinación lineal de cada bloque, $\operatorname{corr}(Y_1a,Y_2b)$; su máximo es el mayor valor singular de $\Sigma_{11}^{-1/2}\Sigma_{12}\Sigma_{22}^{-1/2}$.
- **¿Por qué la canónica puede ser alta sin que lo sea ninguna correlación entre dos variables?**
  Respuesta: Porque combina variables redundantes de cada bloque y descuenta esa redundancia con $\Sigma_{11}^{-1/2}$ y $\Sigma_{22}^{-1/2}$.
- **¿Qué relación hay entre las correlaciones canónicas y los ángulos principales?**
  Respuesta: Son los cosenos de los ángulos principales entre los subespacios generados por las columnas de los dos bloques.
- **¿Qué hace el doble centrado $-\frac12JD^{(2)}J$?**
  Respuesta: Convierte las distancias al cuadrado en la matriz de Gram $XX^\top$ de los puntos centrados.
- **¿Qué significa un valor propio negativo de $B$?**
  Respuesta: Que las distancias no son euclídeas: ningún conjunto de puntos de un espacio euclídeo las reproduce.
- **¿Qué relación hay entre el escalamiento clásico y el ACP?**
  Respuesta: Con distancias euclídeas entre las filas de $Z$, los valores propios de $B$ divididos entre $n$ son los del ACP y las coordenadas son las componentes principales.
- **¿Qué mide el stress-1 de Kruskal y por qué hay mínimos locales?**
  Respuesta: La distancia entre las del mapa y sus disparidades monótonas, relativa al tamaño del mapa; el problema no es convexo y depende de la configuración de partida.
- **¿Qué tienen en común todas las técnicas del curso?**
  Respuesta: Una SVD de una tabla con una métrica sobre las columnas y pesos sobre las filas; cambian solo la tabla, la métrica y los pesos.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es la correlación canónica regularizada y por qué hace falta cuando hay más variables que casos?
   Pista: busca «regularized canonical correlation analysis ridge high dimensional».
2. ¿Qué es la correlación canónica por núcleos (*kernel CCA*) y cuándo es útil?
   Pista: busca «kernel canonical correlation analysis nonlinear relation between views».
3. ¿Cómo se relacionan la correlación canónica y los mínimos cuadrados parciales (*partial least squares*, PLS)?
   Pista: busca «canonical correlation analysis versus partial least squares covariance maximization».
4. ¿Cómo se alinean más de dos configuraciones a la vez con el análisis de Procrustes generalizado?
   Pista: busca «generalized Procrustes analysis Gower consensus configuration».
5. ¿Qué diferencia hay entre el *stress* bruto de `MDS` en scikit-learn y su versión normalizada, y cómo se compara con el *stress*-1 de Kruskal?
   Pista: busca «scikit-learn MDS normalized_stress Kruskal stress-1».

## Para saber más

### Para saber más

- [Canonical correlation](https://en.wikipedia.org/wiki/Canonical_correlation) · la definición, el cálculo por SVD y las pruebas, en inglés
- [Multidimensional scaling](https://en.wikipedia.org/wiki/Multidimensional_scaling) · el escalamiento clásico, el métrico y el no métrico, en inglés
- [Stress majorization](https://en.wikipedia.org/wiki/Stress_majorization) · el paso de Guttman o SMACOF, en inglés
- [Cross decomposition (scikit-learn)](https://scikit-learn.org/stable/modules/cross_decomposition.html) · CCA y los mínimos cuadrados parciales, en inglés
- [cancor (R)](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/cancor.html) · la correlación canónica en R base, en inglés
- [cmdscale (R)](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/cmdscale.html) · el escalamiento clásico en R base, en inglés
- [isoMDS (paquete MASS de R)](https://stat.ethz.ch/R-manual/R-devel/library/MASS/html/isoMDS.html) · el escalamiento no métrico de Kruskal, en inglés
- [Valores singulares (Álgebra lineal avanzada)](https://aaramirez.github.io/mate-algebra-lineal-avanzada/12-valores-singulares.html) · la SVD que sostiene todo el curso
- [Modelo lineal multivariante (Modelos lineales)](https://aaramirez.github.io/mate-modelos-lineales/14-modelo-lineal-multivariante.html) · la T^2 de Hotelling, el MANOVA y las pruebas de Wilks
