---
titulo: "El análisis general: ajustes en Rᵖ y en Rⁿ"
curso: "Análisis multivariante"
posicion: "Capítulo 02 de 11"
url: https://aaramirez.github.io/mate-multivariante/02-analisis-general.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# El análisis general: ajustes en Rᵖ y en Rⁿ

*Hay un solo problema detrás del análisis de componentes principales, de correspondencias, del discriminante y de media docena de métodos más: dada una nube de puntos con pesos, encontrar el subespacio donde su sombra conserva la mayor inercia. Se resuelve de un golpe con la descomposición en valores singulares, y el teorema de Eckart-Young garantiza que ninguna otra tabla del mismo rango se parece más a la original.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-multivariante/02-analisis-general.html.

El material de Matemática está en proceso de curado: puede tener errores.

Un mapa de carreteras es una buena fotografía de un país en tres dimensiones aplastado en dos: se pierde la altura y se conserva casi todo lo demás. Resumir una tabla de 60 ciudades por 15 indicadores es lo mismo, con un plano en lugar de un papel. Lo que cambia entre un método y otro es solo qué se aplasta y cómo se pesa. Este capítulo resuelve **el** problema una vez, con la tabla que ya conoces del [capítulo 1](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html), y los siguientes lo usan sin repetirlo. Los datos son los del país ficticio.

## Las dos nubes: individuos en Rᵖ y variables en Rⁿ

Sea $X$ la tabla de $n=60$ filas (ciudades) y $p=15$ columnas (indicadores), **centrada** con los pesos. Cada fila es un punto de $\mathbb R^p$: la **nube de individuos**. Cada columna es un punto de $\mathbb R^n$: la **nube de variables**. Las dos nubes son la misma tabla leída por filas o por columnas (la figura «La misma tabla, dos nubes» del [cap. 1](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html)).

**Definición 2.1** (pesos, métrica e inercia). Cada individuo $i$ tiene un **peso** $d_i>0$ con $\sum_i d_i=1$ (matriz diagonal $D$). Las distancias entre individuos se miden con una **métrica** $M$ simétrica y definida positiva, de modo que $\|x\|_M^2=x^\top Mx$. La **inercia** (*inertia*) de la nube es

$$
I=\sum_{i=1}^n d_i\,\|x_i\|_M^2=\operatorname{tr}(X^\top D\,X\,M),\tag{2.1}
$$

la media ponderada de las distancias al cuadrado al centro de gravedad (que está en el origen).

Al principio basta el caso más simple, $M=I$ y $d_i=1/n$ con la tabla estandarizada $Z$ del capítulo 1. Entonces cada columna tiene varianza 1, la inercia total es $I=p=15$ (la traza de la matriz de correlaciones) y es lo que se reparte entre los ejes. La sección final muestra que cualquier $M$ y $D$ se reduce a este caso. Por ejemplo, La Capital está a $\|z\|^2=75{,}057$ del centro, y aporta $75{,}057/60=1{,}251$ de los 15: el 8,3 % de la inercia, por ser la más extrema.

Se usa la matriz $A=X/\sqrt n$ ($60\times15$), de modo que $A^\top A=X^\top X/n=C$ es la matriz de covarianzas (de correlaciones si $X=Z$) y $\|A\|^2=\sum a_{ij}^2=I$. Todo lo que sigue sale de esta sola matriz.

## Ajuste de la nube de individuos: maximizar la inercia proyectada

> **Imagínalo así.** Una linterna ilumina un objeto y proyecta una sombra en la pared. Según desde dónde alumbres, la sombra es una mancha estrecha o una silueta que muestra bien la forma. El ajuste busca la dirección desde la que la sombra de la nube es lo más extendida posible.

Proyectar sobre la recta de dirección $u$ (con $\|u\|=1$) manda $x_i$ a $(x_i^\top u)\,u$. Por el teorema de Pitágoras, $\|x_i\|^2=(x_i^\top u)^2+\|x_i-(x_i^\top u)u\|^2$. Promediando con los pesos, la inercia total es la **inercia proyectada** más la **inercia perdida**, y la proyectada es

$$
\sum_i d_i\,(x_i^\top u)^2=u^\top X^\top DXu=u^\top Cu=\|Au\|^2 .\tag{2.2}
$$

Como la suma es fija, **maximizar la inercia proyectada es minimizar la perdida**: es el problema de Pearson de 1901, la recta que más se acerca a la nube.

*Diagrama: **Pitágoras en la nube.** Tiempo de viaje y ciclovías (estandarizados) de las 60 ciudades, con una recta de prueba y sus segmentos de pérdida, y la inercia proyectada y la perdida según el ángulo de la recta. Suman siempre 2, la inercia total de estos dos indicadores. El máximo, 1,296, ocurre en el primer vector propio de $C$.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html#02-diagrama-1))

**Teorema 2.2** (la inercia proyectada máxima es el mayor valor propio). Sea $C=A^\top A$, simétrica y semidefinida positiva, con valores propios $\lambda_1\ge\dots\ge\lambda_p\ge0$ y vectores propios ortonormales $a_1,\dots,a_p$. Entonces $\max_{\|u\|=1}u^\top Cu=\lambda_1$, alcanzado en $a_1$; y entre los $u$ unitarios ortogonales a $a_1,\dots,a_{k-1}$, el máximo es $\lambda_k$, alcanzado en $a_k$.

**Demostración · [Teorema 2.2](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html#mv02-teo-max).** *Por el teorema espectral.* Los $a_k$ forman una base ortonormal, así que $u=\sum_kc_ka_k$ con $\sum_kc_k^2=\|u\|^2=1$, y $u^\top Cu=\sum_k\lambda_kc_k^2\le\lambda_1\sum_kc_k^2=\lambda_1$, con igualdad para $u=a_1$. Si además $u\perp a_1,\dots,a_{k-1}$, entonces $c_1=\dots=c_{k-1}=0$ y la suma es $\sum_{j\ge k}\lambda_jc_j^2\le\lambda_k$, con igualdad en $a_k$.

*Por Lagrange.* Se maximiza $u^\top Cu$ con la restricción $u^\top u=1$. El máximo existe, porque la esfera unidad es un conjunto compacto y $u\mapsto u^\top Cu$ es continua (teorema de Weierstrass). El lagrangiano $u^\top Cu-\mu(u^\top u-1)$ tiene gradiente $2Cu-2\mu u$, que se anula si y solo si $Cu=\mu u$: los puntos críticos son vectores propios, y en ellos $u^\top Cu=\mu u^\top u=\mu$. El máximo es el mayor valor propio. Para el eje $k$ se añaden las restricciones $u^\top a_j=0$ con multiplicadores $\nu_j$, y el gradiente da $Cu-\mu u-\sum_j\nu_ja_j=0$. Al multiplicar por $a_l^\top$ queda $\lambda_la_l^\top u-\mu a_l^\top u-\nu_l=0$, y como $a_l^\top u=0$, $\nu_l=0$: se vuelve a $Cu=\mu u$ con $u\perp a_1,\dots,a_{k-1}$, y el mayor $\mu$ posible es $\lambda_k$.

∎

Los $a_k$ son los **ejes principales** (*principal axes*). Las **coordenadas** de los individuos sobre el eje $k$ son $F_k=Xa_k$, una columna de $n$ números. Tienen media 0 (los datos están centrados) y su inercia es $\sum_i d_iF_{ik}^2=a_k^\top Ca_k=\lambda_k$. Además $F_k^\top DF_l=a_k^\top Ca_l=\lambda_l a_k^\top a_l=0$: los factores no están correlacionados. La inercia total se reparte así, $I=\sum_k\lambda_k$, y el **porcentaje de inercia** del eje $k$ es $\lambda_k/I$. Con las ciudades, $\lambda_1=8{,}4533$ y $\lambda_2=3{,}2971$ de 15: el plano de los dos primeros ejes retiene el 78,34 %.

Un caso de dos indicadores se resuelve a mano y enseña lo esencial.

**Ejemplo 2.3** (dos indicadores estandarizados). Con el ingreso y la esperanza de vida estandarizados, $C=\begin{pmatrix}1&\rho\\\rho&1\end{pmatrix}$ con $\rho=0{,}809$. Los valores propios son $\lambda=1\pm\rho$ y los ejes, las diagonales $(1,1)/\sqrt2$ y $(1,-1)/\sqrt2$: $\lambda_1=1{,}809$ y $\lambda_2=0{,}191$. La recta que mejor resume la nube conserva cerca del 90 % de la inercia, que es 2. Cuanto más cerca de 1 la correlación, más delgada la nube y menos se pierde. Y con solo dos indicadores estandarizados los ejes siempre son las diagonales: la orientación de la nube la fija el signo de $\rho$, y solo la proporción depende de su tamaño.

Si $\rho=0$, los dos valores propios son iguales y todas las direcciones son óptimas: la nube es una bola y no hay eje que elegir. Ese es el caso de los **valores propios casi iguales**, en el que el eje es inestable y cambia mucho si se cambian unas pocas filas (el [capítulo 5](https://aaramirez.github.io/mate-multivariante/05-componentes-multidimensionales.html) lo mide).

> **Laboratorio interactivo: Gira una recta por la nube en 2D y mira cómo la inercia proyectada llega a su máximo en el primer vector propio**
>
> Eliges un par de indicadores de las ciudades y si estandarizas o solo centras. Arrastras la recta por la nube (o usas el deslizador del ángulo): se ven los segmentos de cada punto a su proyección y, abajo, las curvas de la inercia proyectada y la perdida, que suman siempre lo mismo. Antes de girar, apuesta hacia dónde apunta la recta óptima y pulsa «Revelar». ¿Qué cambia con «solo centrada»? ¿Y si las dos varianzas son parecidas?
>
> Arrastra la recta sobre la nube (o usa el deslizador). Cada ciudad se proyecta sobre la recta; la inercia proyectada es el promedio de los cuadrados de las proyecciones y la perdida, el de los cuadrados de los segmentos. Siempre suman la inercia total de la nube (el teorema de Pitágoras). Con «solo centrada» el indicador de mayor varianza se adueña del eje; con «reducida» cada uno cuenta igual.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/02-analisis-general.html#02-lab-1

Hay una lectura geométrica de esta suma. La inercia del eje $k$ es la **varianza** de la columna $F_k$, y los ejes no tienen por qué ser los de las variables originales: cada uno es una combinación lineal de los indicadores, $F_k=\sum_ja_{jk}x^j$, con los pesos $a_{jk}$ que se leen en las **cargas** (*loadings*). Por eso el primer factor de las ciudades, que mezcla alquiler, canasta, ingreso, esperanza de vida y empleo informal, funciona como un «índice de desarrollo» que nadie midió: sale de las propias correlaciones de los datos.

**Cómo se calcula.** Se podría diagonalizar $C$, pero la **descomposición en valores singulares** (*singular value decomposition*, SVD) de $A$ lo da todo de una vez:

$$
A=\sum_{k=1}^{r}s_k\,v_k\,u_k^\top ,\qquad s_1\ge\dots\ge s_r>0 ,\tag{2.3}
$$

con $u_k\in\mathbb R^p$ y $v_k\in\mathbb R^n$ ortonormales y $r$ el rango. Se tiene $A^\top A=\sum_ks_k^2u_ku_k^\top$, de modo que $a_k=u_k$ y $\lambda_k=s_k^2$ (para $A=Z/\sqrt n$: $s_1=2{,}9075$, $s_2=1{,}8158$, $s_3=1{,}1335$, cuyos cuadrados son los $\lambda$ de arriba). Y $F_k=Xa_k=\sqrt n\,Au_k=\sqrt n\,s_kv_k$. Las bibliotecas numéricas calculan la SVD sin formar $C$, que es más estable.

*Diagrama: **El cálculo del análisis general.** La tabla centrada $X$ se escala a $\tilde Y=X/\sqrt n$. Se diagonaliza la matriz pequeña ($15\times15$) o la grande ($60\times60$), que comparten valores propios no nulos. De ahí salen los ejes, las dos nubes de coordenadas y las ayudas a la interpretación.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html#02-diagrama-2))

## Ajuste de la nube de variables

Las columnas de $X$ son puntos de $\mathbb R^n$. Allí la métrica natural es la de los pesos: $\langle x,y\rangle_D=x^\top Dy$, de modo que $\|x^j\|_D^2$ es la varianza de la variable $j$ y el producto escalar es su covarianza. Con las columnas estandarizadas, todas las variables están sobre la esfera unidad y el coseno entre dos es su correlación: dos indicadores muy correlacionados apuntan en la misma dirección.

El ajuste es el mismo problema. Con $b$ unitario para $D$ ($b^\top Db=1$) y $v=D^{1/2}b$, la inercia de las variables proyectadas sobre la recta de $b$ es

$$
\sum_j\langle x^j,b\rangle_D^2=\sum_{j}\big(x^{j\top}Db\big)^2=\|X^\top Db\|^2=\|A^\top v\|^2=v^\top AA^\top v ,\tag{2.4}
$$

con $A=D^{1/2}X$ (con $D=I/n$ es el mismo $A$ de antes; la sección sigue con $D$ cualquiera). El teorema de la sección anterior, aplicado a $AA^\top$ ($n\times n$), dice que el eje óptimo es el vector propio de mayor valor propio. Resta ver que son los mismos valores propios.

**Proposición 2.4** (los dos ajustes comparten valores propios). Las matrices $A^\top A$ ($p\times p$) y $AA^\top$ ($n\times n$) tienen los mismos valores propios no nulos, con la misma multiplicidad. Si $A^\top Au=\lambda u$ con $\lambda>0$ y $\|u\|=1$, entonces $v=Au/\sqrt\lambda$ es un vector propio unitario de $AA^\top$ con el mismo $\lambda$.

**Demostración · [Proposición 2.4](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html#mv02-prop-mismos).** $AA^\top(Au)=A(A^\top Au)=\lambda\,Au$, y $Au\ne0$ porque $\|Au\|^2=u^\top A^\top Au=\lambda>0$. Así $Au$ es vector propio de $AA^\top$ para $\lambda$, con norma $\sqrt\lambda$, de donde $v=Au/\sqrt\lambda$ es unitario. Al aplicar lo mismo a $A^\top$ se obtiene el camino de vuelta, $u=A^\top v/\sqrt\lambda$, y las dos asignaciones son inversas una de otra: respetan las multiplicidades.

∎

Con $v_k=Au_k/s_k$ se recupera la SVD: $Au_k=s_kv_k$ y $A^\top v_k=s_ku_k$. Las **coordenadas de las variables** sobre el eje $k$ son $G_{jk}=\langle x^j,b_k\rangle_D$ con $b_k=D^{-1/2}v_k$ (unitario para $D$; si $D=I/n$, $b_k=\sqrt n\,v_k$), es decir

$$
G_k=A^\top v_k=s_k\,u_k .\tag{2.5}
$$

Como $F_k=s_kD^{-1/2}v_k$ (se demuestra en la sección siguiente), $b_k=F_k/s_k$; con las columnas estandarizadas, $G_{jk}$ es la covarianza de $z^j$ con $F_k/s_k$, que es la **correlación** entre el indicador $j$ y el factor $k$ (el [capítulo 4](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html) la usa para interpretar). Con las ciudades, el primer eje es el *desarrollo*: la canasta tiene coordenada 0,950, el ingreso 0,911, y el empleo informal $-0{,}930$. El segundo es el *clima*: la temperatura tiene 0,951 y la lluvia $-0{,}936$. Los signos de los ejes son arbitrarios: aquí se fija que la mayor coordenada de cada eje sea positiva.

*Diagrama: **Las dos nubes en el primer plano.** A la izquierda, las 60 ciudades por región en los ejes 1 (56,4 %) y 2 (22,0 %): La Capital a la derecha (7,97; 2,08), Dunas arriba a la izquierda. A la derecha, las 15 variables en el círculo de correlaciones: alquiler, canasta, médicos, ingreso y esperanza de vida apuntan con el eje 1; temperatura y sol, hacia arriba; lluvia, hacia abajo.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html#02-diagrama-3))

## Relación entre los dos ajustes: las fórmulas de transición

Cada nube se calcula desde la otra. Esa es la razón por la que un gráfico de ciudades y uno de variables pueden leerse juntos.

**Teorema 2.5** (fórmulas de transición). Con los factores $F_k=Xa_k$ de los individuos y las coordenadas $G_k$ de las variables, para $s_k>0$:

$$
F_k=\frac1{s_k}\,X\,G_k ,\qquad G_k=\frac1{s_k}\,X^\top D\,F_k .\tag{2.6}
$$

**Demostración · [Teorema 2.5](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html#mv02-teo-trans).** Vale para $D$ diagonal cualquiera, con $A=D^{1/2}X$ y la SVD $Au_k=s_kv_k$, $A^\top v_k=s_ku_k$. De $G_k=s_ku_k$ se sigue $u_k=G_k/s_k$, y entonces $F_k=Xa_k=Xu_k=\frac1{s_k}XG_k$. Para la segunda, $D^{1/2}F_k=D^{1/2}Xu_k=Au_k=s_kv_k$, de modo que $F_k=s_kD^{-1/2}v_k$ y $D^{1/2}v_k=D^{1/2}D^{1/2}F_k/s_k=DF_k/s_k$. Entonces $G_k=A^\top v_k=X^\top D^{1/2}v_k=\frac1{s_k}X^\top DF_k$. Con $D=I/n$ es el caso que se usó arriba: $F_k=\sqrt n\,s_kv_k$.

∎

Leídas por componentes, dicen que la coordenada de una ciudad es una suma ponderada de las coordenadas de los indicadores, $F_{ik}=\frac1{s_k}\sum_jx_{ij}G_{jk}$, y que la de un indicador es una suma ponderada de las coordenadas de las ciudades. Para La Capital en el eje 1: sus 15 valores estandarizados, multiplicados por las coordenadas de los indicadores y divididos entre $s_1=2{,}9075$, suman 7,968, la coordenada directa. Mandan el alquiler (1,41), la canasta, el pasaje, los médicos, el transporte público y el ingreso: los indicadores en que La Capital es extrema y que pesan en el eje.

*Diagrama: **Las fórmulas de transición con números.** Izquierda: los 15 términos $z_{ij}G_{j1}/s_1$ de La Capital, que suman 7,968. Derecha: el ingreso frente al factor 1 de las 60 ciudades; la recta tiene pendiente $G_{j1}/s_1=0{,}313$ y la coordenada del ingreso es $G_{j1}=0{,}911$.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html#02-diagrama-4))

*Diagrama: **El diagrama de dualidad** (*duality diagram*). $X$ lleva $\mathbb R^p$ en $\mathbb R^n$ y $X^\top$ de vuelta, con $D$ los pesos de los individuos y $M$ la métrica de los indicadores. Los operadores $X^\top D\,X\,M$ (de los individuos) y $XMX^\top D$ (de las variables) comparten los valores propios no nulos, los $s_k^2$ de la SVD de $D^{1/2}XM^{1/2}$, la tabla ya ponderada por la métrica y los pesos (con $M=I$ y $D=I/n$ es la $A$ de antes).* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html#02-diagrama-8))

> **Laboratorio interactivo: Las fórmulas de transición: cambia un valor de una ciudad y mira cómo se recalculan las coordenadas de las variables, y al revés**
>
> Un juguete con 12 ciudades de la tabla de carreteras y 5 indicadores. Eliges una ciudad y un indicador y cambias solo ese valor, en desviaciones típicas: el análisis se recalcula completo. Mira cómo se mueven la ciudad (que sale de su sitio por un solo valor) y las flechas del círculo, y comprueba en la lectura que las dos fórmulas de transición siguen valiendo con diferencias de redondeo. ¿Qué pasa si una ciudad se vuelve muy extrema en un indicador? ¿Cuándo se mezclan los ejes 1 y 2?
>
> Un juguete con las 12 ciudades de la tabla de carreteras y cinco indicadores (temperatura, lluvia, ingreso, esperanza de vida y médicos). Cambias un valor de una ciudad en desviaciones típicas del indicador, y el análisis se recalcula completo. Mira cómo se mueven a la vez la ciudad y las flechas, y comprueba abajo que las fórmulas de transición siguen valiendo exactamente. Si dos valores propios se cruzan, los ejes 1 y 2 intercambian lugar. Toca una ciudad o una flecha para elegirla.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/02-analisis-general.html#02-lab-3

## Reconstitución de los datos y el teorema de Eckart-Young

La SVD (ecuación [(2.3)](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html#eq:mv02-svd)) escribe la tabla como suma de **matrices de rango uno**, una por factor. Si se conservan solo las $r$ primeras se obtiene $A_r=\sum_{k\le r}s_kv_ku_k^\top$, la **reconstitución de rango $r$**. Para medir lo cerca que está de $A$ se usa la **norma de Frobenius** (*Frobenius norm*), $\|B\|^2=\sum_{ij}b_{ij}^2=\operatorname{tr}(B^\top B)$. Como $\operatorname{tr}(A^\top A)=\sum_ks_k^2$, resulta $\|A\|^2=\sum_ks_k^2=I$: la inercia es el tamaño de la tabla, y se reparte entre los factores.

**Teorema 2.6** (Eckart-Young). Sea $A$ de $n\times p$ con valores singulares $s_1\ge s_2\ge\dots$. Entre todas las matrices $B$ de rango a lo sumo $r$,

$$
\|A-B\|^2\ \ge\ \sum_{k>r}s_k^2 ,\tag{2.7}
$$

y la igualdad se alcanza en $B=A_r$. Es decir, la reconstitución con los $r$ primeros factores es la mejor aproximación de rango $r$, y su error al cuadrado es la suma de los valores propios descartados.

**Demostración · [Teorema 2.6](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html#mv02-teo-ey).** *Se alcanza.* $A-A_r=\sum_{k>r}s_kv_ku_k^\top$, y como los $v_k$ y los $u_k$ son ortonormales, $\|A-A_r\|^2=\operatorname{tr}\big((A-A_r)^\top(A-A_r)\big)=\sum_{k>r}s_k^2$.

*Nadie lo mejora.* Sea $B$ de rango $\le r$. Sus columnas están en un subespacio $S\subset\mathbb R^n$ de dimensión $r$, con una base ortonormal reunida en $Q$ ($n\times r$); $P=QQ^\top$ es el proyector sobre $S$. Para cada columna $a$ de $A$, el punto de $S$ más cercano es $Pa$, así que $\|a-b\|\ge\|a-Pa\|$ para toda $b\in S$, y sumando las columnas, $\|A-B\|^2\ge\|A-PA\|^2$. Por Pitágoras ($a-Pa\perp Pa$), $\|A-PA\|^2=\|A\|^2-\|PA\|^2=\|A\|^2-\|Q^\top A\|^2$.

Falta acotar $\|Q^\top A\|^2$. De $Q^\top A=\sum_ks_k(Q^\top v_k)u_k^\top$ y la ortonormalidad de los $u_k$ sale $\|Q^\top A\|^2=\sum_ks_k^2w_k$ con $w_k=\|Q^\top v_k\|^2=v_k^\top Pv_k$. Estos pesos cumplen $0\le w_k\le1$ (un proyector no alarga) y $\sum_kw_k\le\operatorname{tr}P=r$: los $v_k$ son parte de una base ortonormal de $\mathbb R^n$, y en esa base la traza de $P$ es la suma de todos los $v^\top Pv$, que son $\ge0$. Entonces

$$
\sum_ks_k^2w_k-\sum_{k\le r}s_k^2=\sum_{k\le r}s_k^2(w_k-1)+\sum_{k>r}s_k^2w_k\le s_r^2\Big(\sum_{k\le r}(w_k-1)+\sum_{k>r}w_k\Big)=s_r^2\Big(\sum_kw_k-r\Big)\le0 ,
$$

porque $w_k-1\le0$ y $s_k^2\ge s_r^2$ si $k\le r$, y $s_k^2\le s_r^2$ si $k>r$. Luego $\|Q^\top A\|^2\le\sum_{k\le r}s_k^2$ y $\|A-B\|^2\ge\|A\|^2-\sum_{k\le r}s_k^2=\sum_{k>r}s_k^2$.

∎

Con las ciudades, $\|A\|^2=15$ y el error de Frobenius al cuadrado de la reconstitución de rango 1, 2 y 3 es **6,5467**, **3,2496** y **1,9648**: justo la suma de los $\lambda$ descartados. Con dos factores se retiene el 78,34 % de la inercia y con cinco el 92,73 %. En la tabla original $Z$ ($\times60$), el error con dos factores es $194{,}98$ repartido en $900$ celdas: un error típico de 0,47 desviaciones típicas por celda. Guardar los dos factores cuesta $k(n+p+1)=152$ números en lugar de 900: es la misma idea de la compresión de imágenes por SVD.

*Diagrama: **Cuánto se pierde.** Izquierda: los 15 valores propios (8,453; 3,297; 1,285;…), con los dos retenidos en verde. Derecha: el error de Frobenius al cuadrado según el número de factores, que baja de 15 a 0 y vale 6,5467; 3,2496 y 1,9648 con 1, 2 y 3. Es exactamente la suma de los valores propios descartados.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html#02-diagrama-5))

*Diagrama: **La tabla y sus reconstituciones.** Mapas de calor de $Z$ (60 ciudades ordenadas por su primer factor, 15 indicadores en cinco grupos), de la reconstitución con 1 factor, con 2 y del error con 2. Con un factor se ve el patrón de desarrollo; con dos, el del clima; el error es pequeño salvo en las movilidades extremas.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html#02-diagrama-6))

> **Laboratorio interactivo: Reconstruye la tabla con 1, 2, 3… factores y mira cómo baja el error de reconstrucción**
>
> Un deslizador fija $k$ de 0 a 15. Tres mapas de calor muestran la tabla estandarizada, la reconstruida con $k$ factores y el error, con las ciudades ordenadas por su primer factor. Una barra marca los valores propios retenidos y los descartados, y la lectura compara el error de Frobenius al cuadrado con la suma de los $\lambda$ descartados. Elige una ciudad para ver sus quince valores reales y reconstruidos. ¿Con cuántos factores se llega al 90 % de la inercia? ¿Qué ciudad y qué indicador tienen el error mayor con $k=2$?
>
> La tabla estandarizada Z se reconstruye como suma de k matrices de rango uno, una por factor, tomando los factores en orden de valor propio. Las ciudades están ordenadas por su primer factor (la más «desarrollada» arriba). Con k = 15 el error es cero; con k = 0 se reconstruye solo el centro. Pasa el ratón o toca una celda de los dos primeros mapas para leerla.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/02-analisis-general.html#02-lab-2

### Práctica (en la terminal): Con `numpy.linalg.svd`, reconstruye la tabla de ciudades con rango k y compara el error de Frobenius con la suma de los valores propios descartados

Si ya hiciste la práctica del capítulo 1, entra en la carpeta `multivariante` y activa el entorno. Si llegas directamente aquí, créala y descarga `ciudades.py` (son datos ficticios). Necesitas Python 3.10 o más reciente.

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

Opcional, solo en Windows: si PowerShell se niega a activar el entorno por la política de ejecución de scripts, escribe una vez `Set-ExecutionPolicy -Scope Process RemoteSigned` (vale solo para esa ventana) y repite la activación.

1. Guarda este programa como `svd_reconstruccion.py` en la carpeta `multivariante`.

```
"""Análisis general por SVD: ajuste, reconstrucción con k factores y teorema de Eckart-Young.
Uso: python svd_reconstruccion.py   (en la carpeta multivariante, con el entorno activado; escribe svd_reconstruccion.png)"""
import matplotlib.pyplot as plt
import numpy as np
from ciudades import ciudades, indicadores

df = ciudades()
nombres = df.ciudad.tolist()
ind = indicadores()
X = df[ind].to_numpy(float)
n, p = X.shape

# Tabla centrada y reducida con pesos 1/n (como en todo el curso)
Z = (X - X.mean(0)) / X.std(0)
A = Z / np.sqrt(n)                       # D^(1/2) Z M^(1/2) con D = I/n, M = I

U, s, Vt = np.linalg.svd(A, full_matrices=False)   # A = U diag(s) Vt
lam = s ** 2
print("valores singulares:", np.round(s[:4], 4))
print("valores propios   :", np.round(lam[:5], 4), " suma =", round(lam.sum(), 4))
print("inercia explicada (%):", np.round(100 * lam[:3] / lam.sum(), 2))

# El signo de cada eje es arbitrario: se fija para que la mayor carga de cada eje sea positiva
signo = np.sign(Vt[np.arange(p), np.abs(Vt).argmax(1)])
U, Vt = U * signo, Vt * signo[:, None]

# Coordenadas de las dos nubes
F = np.sqrt(n) * U * s                   # ciudades: F_k = s_k D^(-1/2) u_k
G = Vt.T * s                             # indicadores: G_k = s_k v_k
i = nombres.index("La Capital")
print(f"La Capital: F1 = {F[i, 0]:.4f}, F2 = {F[i, 1]:.4f}")

# Fórmula de transición: F = (1/s) Z G
print("transicion:", round(float(Z[i] @ G[:, 0] / s[0]), 4), "frente a", round(float(F[i, 0]), 4))

# Eckart-Young: error de reconstrucción de rango k = suma de los λ descartados
print("\n k   error (Frobenius al cuadrado)   suma de lambda descartados   inercia retenida")
for k in (1, 2, 3, 5):
    Ak = (U[:, :k] * s[:k]) @ Vt[:k]
    err = np.linalg.norm(A - Ak, "fro") ** 2
    print(f"{k:>2}   {err:>29.4f}   {lam[k:].sum():>26.4f}   {100 * lam[:k].sum() / lam.sum():>14.2f} %")

# ¿Y una tabla de rango 2 cualquiera? Ninguna le gana a la SVD
rng = np.random.default_rng(2026)
Q, _ = np.linalg.qr(rng.normal(size=(n, 2)))        # un subespacio de rango 2 al azar
err_azar = np.linalg.norm(A - Q @ (Q.T @ A), "fro") ** 2
print(f"\nrango 2 con un subespacio al azar: error = {err_azar:.4f} (mayor que {lam[2:].sum():.4f})")

fig, ejes = plt.subplots(1, 2, figsize=(10, 3.8))
ejes[0].bar(range(1, p + 1), lam, color=["#2a9d6a" if k < 2 else "#d9644a" for k in range(p)])
ejes[0].set_xlabel("factor")
ejes[0].set_ylabel("valor propio")
ejes[0].set_title("Valores propios (suman 15)")
err = [lam[k:].sum() for k in range(p + 1)]
ejes[1].plot(range(p + 1), err, "o-", color="#d9644a")
ejes[1].set_xlabel("factores retenidos k")
ejes[1].set_ylabel("error² de reconstrucción")
ejes[1].set_title("Eckart-Young: error = suma de λ descartados")
plt.tight_layout()
plt.savefig("svd_reconstruccion.png", dpi=120)
plt.show()
```

2. Ejecútalo:

```
python svd_reconstruccion.py
```

**Qué observar:** el error con rango 1, 2, 3 y 5 coincide, hasta el último decimal, con la suma de los valores propios descartados (6,5467; 3,2496; 1,9648; 1,0909). Esa es la igualdad de Eckart-Young. Un subespacio de rango 2 elegido al azar da un error de 14,64, mucho mayor que 3,25: el óptimo no se acerca por casualidad. La transición da la misma coordenada de La Capital (7,9679) que el cálculo directo. El signo de cada eje depende de la implementación de la SVD, y por eso el programa lo fija. Cambia `(1, 2, 3, 5)` por `range(1, 16)` y verás el error llegar a cero.

## Contribuciones y calidad de representación

Un plano no cuenta toda la historia: ¿qué ciudades lo construyen y cuáles están bien dibujadas?

**Definición 2.7** (contribución y calidad de representación). La **contribución** (*contribution*, CTR) del individuo $i$ al eje $k$ es $\mathrm{CTR}_{ik}=d_iF_{ik}^2/\lambda_k$. La **calidad de representación** (*squared cosine*) es $\cos^2_{ik}=F_{ik}^2/\|x_i\|^2$, el coseno al cuadrado del ángulo entre el vector $x_i$ y el eje. Para las variables, con $G_{jk}$ en lugar de $F_{ik}$ y $\|x^j\|_D^2$ en el denominador.

**Proposición 2.8** (las sumas valen lo que deben). En cada eje $k$, las contribuciones de los individuos suman 1. Para cada individuo, los $\cos^2$ sobre todos los ejes suman 1. Para cada variable, igual; y las coordenadas de las variables en el eje $k$ cumplen $\sum_jG_{jk}^2=\lambda_k$.

**Demostración · [Proposición 2.8](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html#mv02-prop-ctr).** Por la sección 2, $\sum_id_iF_{ik}^2=\lambda_k$, y dividir entre $\lambda_k$ da $\sum_i\mathrm{CTR}_{ik}=1$. Los $a_k$ forman una base ortonormal de $\mathbb R^p$ y $F_{ik}=x_i^\top a_k$ es la coordenada de $x_i$ en esa base, así que $\|x_i\|^2=\sum_kF_{ik}^2$ (Parseval) y $\sum_k\cos^2_{ik}=1$. Para las variables, $G_k=s_ku_k$ tiene $\|G_k\|^2=s_k^2=\lambda_k$; y la columna $j$ de $A$ tiene norma al cuadrado $\sum_ks_k^2u_{jk}^2=\sum_kG_{jk}^2$ (es la SVD fila a fila), de modo que $\sum_k\cos^2_{jk}=1$.

∎

El $\cos^2$ de un individuo en un plano es la suma de los dos ejes. La distancia al cuadrado que se pierde al proyectar es $\|x_i\|^2(1-\cos^2)$. En la práctica, una contribución mayor que $1/n=1{,}67\,\%$ (el promedio) marca las ciudades que arman el eje, y un $\cos^2$ bajo avisa que **la posición en el plano no es fiable**. La Capital tiene un $\cos^2$ de 0,846 en el eje 1 y 0,058 en el 2, 0,903 en el plano, y aporta el 12,52 % del eje 1: pesa mucho, pero está bien dibujada. Valle Sereno, en cambio, tiene 0,156 en el plano: no es una ciudad extrema, pero su distancia al centro está casi toda fuera del plano, y por eso su posición en el plano no dice nada. Las que más arman el eje 2 (clima) son Solana (6,66 %), Los Pinos, Niebla Alta, Bosque Alto y Dunas. Entre las variables, la temperatura tiene 0,94 en el plano y las ciclovías 0,045: el primer plano no ve el eje 3, el de la ciclovía.

*Diagrama: **Quién arma el plano y quién está bien dibujado.** Para ocho ciudades, el $\cos^2$ en el eje 1, en el eje 2 y en el resto, y la contribución a los ejes 1 y 2. La Capital: 0,903 y 12,52 % del eje 1. Dunas y Solana arman el eje 2 (4,95 % y 6,66 %). Valle Sereno solo tiene 0,156 en el plano y sus contribuciones son casi cero.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html#02-diagrama-7))

## El análisis general ponderado: métricas y pesos

Hasta aquí los pesos eran $1/n$ y la métrica la identidad. Cada método multivariante elige otros. Un ejemplo: las ciudades grandes deberían pesar más que las de 20 mil habitantes, o los indicadores deberían medirse en sus propias unidades. Todo cabe en una **tripleta** (*triplet*) $(X,M,D)$: la tabla $X$ centrada con la media ponderada ($\mathbf 1^\top DX=0$), la métrica $M$ de $\mathbb R^p$ y los pesos $D$ (la métrica de $\mathbb R^n$).

**Teorema 2.9** (el análisis general es una SVD). Sea $A=D^{1/2}XM^{1/2}$ con SVD $A=\sum_ks_kv_ku_k^\top$. Entonces la inercia proyectada $\sum_id_i(x_i^\top Ma)^2$ sobre los $a$ con $a^\top Ma=1$ es máxima en $a_1=M^{-1/2}u_1$ con valor $s_1^2$, y los ejes siguientes son $a_k=M^{-1/2}u_k$. Las coordenadas son

$$
F_k=XMa_k=s_k\,D^{-1/2}v_k ,\qquad G_k=s_k\,a_k ,\tag{2.8}
$$

y valen las fórmulas de transición, la descomposición de la inercia $I=\sum_ks_k^2$, las contribuciones y los $\cos^2$.

**Demostración · [Teorema 2.9](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html#mv02-teo-gral).** Con $\tilde a=M^{1/2}a$ la restricción $a^\top Ma=1$ es $\|\tilde a\|=1$ y $\sum_id_i(x_i^\top Ma)^2=\|D^{1/2}XMa\|^2=\|D^{1/2}XM^{1/2}\tilde a\|^2=\|A\tilde a\|^2$: es el problema del teorema de la sección 2 para la matriz $A$, con solución $\tilde a=u_k$ y valor $s_k^2$. Luego $a_k=M^{-1/2}u_k$, que cumple $a_k^\top Ma_l=u_k^\top u_l=\delta_{kl}$. Para las coordenadas, $D^{1/2}F_k=D^{1/2}XM^{1/2}u_k=Au_k=s_kv_k$, de donde $F_k=s_kD^{-1/2}v_k$; y con $b_k=D^{-1/2}v_k$, unitario para $D$, $G_k=X^\top Db_k=X^\top D^{1/2}v_k=M^{-1/2}A^\top v_k=s_ka_k$. De $Au_k=s_kv_k$ y $A^\top v_k=s_ku_k$ se deducen las transiciones, como en la sección 4. La varianza de $F_k$ es $\|D^{1/2}F_k\|^2=s_k^2$. Por último, el error en la norma $\|B\|_{D,M}^2=\|D^{1/2}BM^{1/2}\|^2$ es el de Frobenius de $A$, de modo que Eckart-Young vale con esa norma.

∎

Cambiar de método es cambiar de tripleta. Si $M=\operatorname{diag}(1/s_j^2)$ la tabla se reduce, y es el análisis de componentes principales (*principal component analysis*, PCA; en español, ACP) normado de $Z$. Con $M=I$ se deja cada indicador en su unidad: manda el de mayor varianza. Con pesos distintos de $1/n$, la ciudad que pesa más arrastra los ejes hacia ella.

*Diagrama: **Todos los métodos son una SVD.** El ACP normado, el ACP sin reducir, el ponderado, las correspondencias, las múltiples, el discriminante y el escalamiento clásico difieren en la tripleta (tabla, métrica, pesos). El cálculo es el mismo.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html#02-diagrama-9))

Con los pesos de la población, La Capital (2 850 de 20 002 mil habitantes) pesa 14,2 % en vez de 1,7 %. En el análisis **normado** el primer valor propio sube de 8,4533 a 9,0143 (el 60,1 % de la inercia) pero el eje gira solo 4°: la métrica manda sobre los pesos. En el análisis **sin reducir** el cambio es enorme: con pesos iguales, el primer eje lo arma la lluvia (0,78, el 57,2 % de la inercia) por ser el indicador de mayor varianza; con la población como peso lo arma el ingreso (0,838, 58,28 %), y el eje gira unos 88°. La conclusión no es qué análisis es «el correcto», sino que **métrica y pesos son decisiones**, y hay que escribirlas.

*Diagrama: **Peso y métrica.** Izquierda: el mapa del país con un círculo por ciudad de área proporcional a su peso (la población). Derecha: el peso de cada indicador en el primer eje sin reducir, con pesos iguales (gris) y con la población como peso (azul).* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html#02-diagrama-10))

> **Laboratorio interactivo: Pesos y métricas: da más peso a las ciudades grandes y mira cómo gira el primer eje del análisis ponderado**
>
> Un deslizador $t$ de 0 a 1 mezcla los pesos iguales ($t=0$) con los pesos por población ($t=1$), y un selector elige la métrica normada o la bruta. El mapa muestra el peso de cada ciudad, las barras los pesos de los indicadores en el primer eje (en gris, el eje sin pesos), y el plano de los dos primeros ejes, las ciudades. La lectura da $\lambda_1$, el porcentaje y el ángulo con el eje de pesos iguales. Antes de moverlo, elige en el selector de apuesta qué análisis gira más al pasar de $t=0$ a $t=1$, el normado o el bruto, y pulsa «Revelar mi apuesta».
>
> Con t = 0, cada ciudad pesa 1/60; con t = 1, pesa su fracción de la población del país (La Capital, 14,2 %). Entre medias, un pesaje mixto (1 − t)/60 + t·población. El análisis centra con la media ponderada, y los indicadores son los mismos 15. Mira cómo gira el primer eje, sobre todo con la métrica bruta, y compara los pesos de cada indicador. Toca una ciudad del mapa o del plano para ver su nombre y su peso.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/02-analisis-general.html#02-lab-4

> **En la práctica.** **La SVD hoy.** `numpy.linalg.svd` y LAPACK la calculan para casi todo; `scikit-learn` ofrece `PCA` y `TruncatedSVD` (la de rango $k$ de Eckart-Young para matrices enormes y dispersas), y en R `svd()`, `FactoMineR` y `ade4` (que lleva el nombre del diagrama de dualidad). El rango $k$ de Eckart-Young es la base de la compresión de imágenes, del análisis semántico latente de textos y de los sistemas de recomendación por factorización de matrices.

## Ejercicios

**Ejercicio 2.1** ★☆☆. Para $C=\begin{pmatrix}3&1\\1&3\end{pmatrix}$, calcula el máximo de $u^\top Cu$ con $\|u\|=1$ y el vector $u$ donde se alcanza. ¿Cuánto vale el mínimo?

**Pista.** Los valores propios de una matriz simétrica $2\times2$ con diagonal $3$ y fuera de la diagonal $1$ son $3\pm1$.

**Solución.** Los valores propios son 4 y 2, con vectores $(1,1)/\sqrt2$ y $(1,-1)/\sqrt2$. El máximo es **4**, en $u=(1,1)/\sqrt2$ (la diagonal), y el mínimo es 2. Con $u=(\cos\theta,\sin\theta)$, $u^\top Cu=3+2\sin\theta\cos\theta=3+\sin2\theta$, que va de 2 a 4.

**Ejercicio 2.2** ★☆☆. En el análisis de las 60 ciudades, $\lambda_1=8{,}4533$ y $\lambda_2=3{,}2971$ y la inercia total es 15. ¿Qué porcentaje de la inercia retiene el plano 1-2 y cuál es el error de Frobenius al cuadrado de la reconstitución de rango 2?

**Solución.** La suma es $11{,}7504$, el $78{,}34\,\%$ de 15. Por Eckart-Young, el error al cuadrado es la inercia descartada: $15-11{,}7504=3{,}2496$.

**Ejercicio 2.3** ★☆☆. La Capital tiene coordenada $F_{i1}=7{,}9679$ en el eje 1, está a $\|z\|^2=75{,}057$ del centro y pesa $1/60$. Calcula su contribución al eje 1 y su $\cos^2$ en ese eje.

**Solución.** $\mathrm{CTR}=\frac{1}{60}\cdot\frac{7{,}9679^2}{8{,}4533}=\frac{63{,}49}{507{,}2}=0{,}1252$, el 12,52 %. $\cos^2=63{,}49/75{,}057=0{,}846$.

**Ejercicio 2.4** ★★☆. Demuestra que $\|A\|^2=\sum_ks_k^2$ y que, para $Z/\sqrt n$, vale 15. ¿Qué pasaría si las variables no estuvieran estandarizadas?

**Pista.** $\|A\|^2=\operatorname{tr}(A^\top A)$ y la traza es la suma de los valores propios.

**Solución.** $\|A\|^2=\sum a_{ij}^2=\operatorname{tr}(A^\top A)=\sum_k\lambda_k=\sum_ks_k^2$. Con $Z/\sqrt n$, $A^\top A=R$, la matriz de correlaciones, con unos en la diagonal: traza 15. Sin estandarizar, la traza es la suma de las varianzas, y el indicador de mayor varianza domina la inercia total (en las ciudades, la lluvia, el ingreso y el sol suman el 91 % de la inercia sin reducir).

**Ejercicio 2.5** ★★☆. Demuestra que los factores $F_k$ y $F_l$ ($k\ne l$) no están correlacionados y que la varianza de $F_k$ es $\lambda_k$.

**Solución.** Con la tabla centrada, la covarianza es $F_k^\top DF_l=a_k^\top X^\top DXa_l=a_k^\top Ca_l=\lambda_la_k^\top a_l$, que es $0$ si $k\ne l$ y $\lambda_k$ si $k=l$, por la ortonormalidad de los vectores propios.

**Ejercicio 2.6** ★★☆. Una matriz $A$ tiene valores singulares $3,\ 2,\ 1$. ¿Cuánto vale el error al cuadrado de su mejor aproximación de rango 1 y de rango 2? Si alguien propone una matriz $B$ de rango 2 con $\|A-B\|^2=0{,}5$, ¿qué se puede decir?

**Solución.** Rango 1: $2^2+1^2=5$; rango 2: $1^2=1$. Por Eckart-Young, toda $B$ de rango $\le2$ cumple $\|A-B\|^2\ge1$, así que el valor 0,5 es imposible: hay un error en el cálculo.

**Ejercicio 2.7** ★★★. Demuestra que duplicar la fila de un individuo es lo mismo, para el análisis general con $M=I$, que doblar su peso y renormalizar.

**Pista.** Compara $X^\top DX$ en los dos casos, antes de normalizar los pesos.

**Solución.** Con la fila 1 duplicada hay $n+1$ filas de peso $1/(n+1)$ y $X^\top DX=\frac1{n+1}\big(2x_1x_1^\top+\sum_{i\ge2}x_ix_i^\top\big)$. Con $n$ filas y pesos $(2,1,\dots,1)/(n+1)$, que es doblar el peso del individuo 1 y renormalizar para que sumen 1, se tiene la misma matriz. Como el análisis solo depende de $X^\top DX$ (y de la media ponderada, que también coincide), los ejes y los valores propios son los mismos.

**Ejercicio 2.8** ★★★. Demuestra que el análisis $(X,M,D)$ con $M=\operatorname{diag}(1/\sigma_j^2)$ sobre $X$ centrada da los mismos $\lambda_k$ y los mismos $F_k$ que el análisis con $M=I$ sobre la tabla reducida $Z$ (con los mismos pesos).

**Solución.** Con $\Delta=\operatorname{diag}(\sigma_j)$, $Z=X\Delta^{-1}$ y $M=\Delta^{-2}$: $D^{1/2}XM^{1/2}=D^{1/2}X\Delta^{-1}=D^{1/2}Z$. Es la misma matriz $A$ en los dos casos, así que tiene la misma SVD, los mismos $s_k$ y $v_k$, y $F_k=s_kD^{-1/2}v_k$ es el mismo. Solo cambian los ejes: $a_k=\Delta u_k$ para $M$ y $a_k=u_k$ para $Z$, porque unos están en unidades originales y los otros en desviaciones típicas.

## Con la IA

### Prompt para la IA: Revisa mi análisis con la tripleta (X, M, D)

```
Te cuento mi tabla (qué son las filas y las columnas, en qué unidades está cada columna) y mi plan para el análisis: si centro o reduzco, qué métrica $M$ y qué pesos $D$ pienso usar. Dime, en este orden: si el centrado es coherente con los pesos (tiene que usar la media ponderada), qué indicadores van a dominar el primer eje con mi métrica, cuántos factores guardar si quiero retener el 80 % de la inercia y qué error de reconstrucción tendría según Eckart-Young. Después dame el código con `numpy.linalg.svd` de $D^{1/2}XM^{1/2}$ y una forma de comprobar que el error de Frobenius al cuadrado coincide con la suma de los valores propios descartados.
```

## La idea clave

Una tabla con pesos $D$ y métrica $M$ es una nube en $\mathbb R^p$ y la misma tabla es otra nube en $\mathbb R^n$. Ajustar es buscar los ejes de máxima inercia proyectada, y el resultado sale de la SVD de $A=D^{1/2}XM^{1/2}$: $\lambda_k=s_k^2$, $F_k=s_kD^{-1/2}v_k$, $G_k=s_ka_k$. Las fórmulas de transición unen las dos nubes. Eckart-Young dice que la reconstitución con los $r$ primeros factores es la mejor de rango $r$, con error igual a la suma de los $\lambda$ descartados; las contribuciones y los $\cos^2$ dicen quién arma cada eje y quién está bien dibujado. Todo esto vale para cualquier $(X,M,D)$.

*Todos los métodos factoriales resuelven el mismo problema: proyectar una nube ponderada sobre el subespacio de máxima inercia.*

## Pruébate

### Pruébate

- **¿Por qué maximizar la inercia proyectada es lo mismo que minimizar la perdida?**
  Respuesta: Porque por Pitágoras la inercia total es la suma de las dos y es fija.
- **¿Qué relación hay entre los valores propios de $A^\top A$ y los de $AA^\top$?**
  Respuesta: Los mismos valores propios no nulos: si $A^\top Au=\lambda u$, entonces $AA^\top(Au)=\lambda Au$.
- **Con 2 factores, el error de Frobenius al cuadrado es 3,2496. ¿De dónde sale?**
  Respuesta: Es la suma de los $\lambda$ descartados ($15-8{,}4533-3{,}2971$), por Eckart-Young.
- **¿Qué indica un $\cos^2$ bajo en el plano?**
  Respuesta: Que la posición de ese individuo en el plano no es fiable, porque casi toda su distancia al centro queda fuera del plano.
- **¿Cuál es el efecto de la métrica $M$ frente al de los pesos $D$?**
  Respuesta: $M$ cambia qué es estar cerca entre indicadores (cuáles dominan el eje); $D$ cambia cuánto cuenta cada individuo. Con las ciudades, la métrica cuenta más.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es la SVD truncada aleatorizada y por qué permite calcular los primeros factores de tablas enormes sin diagonalizar nada?
   Pista: busca «randomized SVD Halko Martinsson Tropp».
2. ¿Qué dice el teorema de Eckart-Young-Mirsky para la norma espectral y por qué el error ahora es $s_{r+1}$?
   Pista: busca «Eckart-Young-Mirsky theorem spectral norm».
3. ¿Cómo se completa una tabla con huecos usando aproximaciones de rango bajo?
   Pista: busca «low-rank matrix completion Netflix prize».

## Para saber más

### Para saber más

- [Singular value decomposition](https://en.wikipedia.org/wiki/Singular_value_decomposition) · la SVD, sus propiedades y aplicaciones, en inglés
- [Low-rank approximation](https://en.wikipedia.org/wiki/Low-rank_approximation) · el teorema de Eckart-Young y sus variantes, en inglés
- [Principal component analysis](https://en.wikipedia.org/wiki/Principal_component_analysis) · el ACP como caso del análisis general, en inglés
- [Matrix norm](https://en.wikipedia.org/wiki/Matrix_norm) · la norma de Frobenius y la espectral, en inglés
- [numpy.linalg.svd](https://numpy.org/doc/stable/reference/generated/numpy.linalg.svd.html) · la función de la práctica, con su documentación
- [TruncatedSVD](https://scikit-learn.org/stable/modules/generated/sklearn.decomposition.TruncatedSVD.html) · el rango k en scikit-learn
- [ade4](https://cran.r-project.org/package=ade4) · el paquete de R de los diagramas de dualidad
