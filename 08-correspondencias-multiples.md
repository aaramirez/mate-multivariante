---
titulo: "Análisis de correspondencias múltiples"
curso: "Análisis multivariante"
posicion: "Capítulo 08 de 11"
url: https://aaramirez.github.io/mate-multivariante/08-correspondencias-multiples.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Análisis de correspondencias múltiples

*La encuesta a 500 residentes hace cinco preguntas (región, medio de transporte, tiempo de viaje, satisfacción y edad) y cada una tiene sus opciones: 18 modalidades en total. El análisis de correspondencias del [cap. 7](https://aaramirez.github.io/mate-multivariante/07-correspondencias-binarias.html) mira dos variables a la vez; aquí se miran todas. El truco es volver cada modalidad una variable indicadora (1 si la persona la eligió, 0 si no) y aplicar a esa tabla de $500\times18$ el mismo ajuste de siempre. Este capítulo demuestra que la inercia total es $(K-Q)/Q=2{,}6$, que la de cada pregunta es $(K_q-1)/Q$, que el análisis de la tabla de indicadoras y el de la tabla de Burt comparten ejes con valores propios al cuadrado, y explica por qué las tasas de inercia salen tan bajas (el primer eje parece explicar 17,76 %) y cómo la corrección de Benzécri las lleva a 83,98 %.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-multivariante/08-correspondencias-multiples.html.

El material de Matemática está en proceso de curado: puede tener errores.

En el [cap. 7](https://aaramirez.github.io/mate-multivariante/07-correspondencias-binarias.html) la tabla era de conteos de dos variables: ciudad y medio de transporte. Pero una encuesta real pregunta muchas cosas a la vez. La encuesta de las 60 ciudades entrevistó a **500 residentes** y a cada uno le preguntó cinco cosas: su región (Norte, Centro o Sur), el medio con el que va al trabajo (a pie, bicicleta, bus, metro, auto o moto), cuánto tarda (menos de 20 minutos, de 20 a 40 o más de 40), cuán satisfecho está con el transporte (baja, media o alta) y su edad (18-34, 35-54 o 55 o más). Cada opción de respuesta es una **modalidad** (*category*; la escuela francesa del análisis de datos dice *modalité*). No hay una sola tabla de contingencia: hay diez, una por cada par de preguntas. El **análisis de correspondencias múltiples** (*multiple correspondence analysis*, ACM) las analiza todas en un solo mapa.

**Observación 8.1** (La encuesta de 500 residentes). $n=500$ personas, $Q=5$ preguntas y $K=18$ modalidades ($K_q=3,6,3,3,3$ para región, medio, tiempo, satisfacción y edad). Las frecuencias: Norte 192, Centro 159, Sur 149; a pie 85, bicicleta 34, bus 191, metro 41, auto 110, moto 39; menos de 20 minutos 108, de 20 a 40 230, más de 40 162; satisfacción baja 214, media 137, alta 149; 18-34 años 183, 35-54 200, 55 o más 117. Está en `ciudades.py` como `encuesta()` y en `encuesta.csv`, con las columnas `region`, `medio`, `tiempo`, `satisfaccion` y `edad`.

*Diagrama: **El análisis de correspondencias múltiples desde la encuesta.** Seis pasos: la encuesta de 500 residentes con 5 preguntas; la tabla disyuntiva completa de $500\times18$; el análisis de correspondencias de esa tabla (masas $1/n$ y $n_j/(nQ)$, métrica $\chi^2$); los valores propios, cuya suma es $(K-Q)/Q=2{,}6$; las coordenadas de modalidades e individuos; y la lectura con contribuciones y la corrección de Benzécri.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/08-correspondencias-multiples.html#08-diagrama-1))

## De una tabla de contingencia a una encuesta con muchas preguntas

> **Imagínalo así.** Dos preguntas de una encuesta son como una tabla de doble entrada: filas las opciones de una, columnas las de la otra, y en cada casilla cuántas personas dieron esa pareja de respuestas. Con cinco preguntas la tabla tendría cinco dimensiones y no cabe en una hoja. La solución es **desarmarla**: en vez de poner juntas las opciones de dos preguntas, se da a cada persona una fila con un 1 en cada opción que eligió y un 0 en las demás. Así la encuesta siempre cabe en una tabla plana de personas por opciones.

Con dos preguntas, el paso de la tabla de contingencia a la encuesta es solo cambiar de cómo se escribe la misma información. La tabla de región por medio de los 500 residentes es de $3\times6$,

$$
\begin{array}{c|cccccc}
 & \text{a pie} & \text{bici} & \text{bus} & \text{metro} & \text{auto} & \text{moto}\\\hline
\text{Norte} & 33 & 6 & 84 & 14 & 30 & 25\\
\text{Centro} & 29 & 12 & 44 & 19 & 47 & 8\\
\text{Sur} & 23 & 16 & 63 & 8 & 33 & 6
\end{array}
$$

y la misma información, persona por persona, es una lista de 500 pares (Sur y auto, Norte y bus, Norte y bus, Centro y bus, Norte y bicicleta, …). Si en la tabla del [cap. 7](https://aaramirez.github.io/mate-multivariante/07-correspondencias-binarias.html) las filas eran las ciudades, ahora cada fila es **una persona**. Cada fila tiene una sola respuesta por pregunta, y de ahí viene toda la estructura del capítulo.

*Diagrama: **De la contingencia a la encuesta.** A la izquierda, la tabla de contingencia región por medio de los 500 residentes. A la derecha, las mismas personas fila por fila y, debajo, la tabla de indicadoras de las dos preguntas, con un 1 en la modalidad elegida de cada una. Con dos preguntas el análisis de la tabla de indicadoras y el de la tabla de contingencia son el mismo, con valores propios relacionados por $\lambda=(1\pm\sqrt{\mu})/2$.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/08-correspondencias-multiples.html#08-diagrama-2))

> **Laboratorio interactivo: Agrega preguntas a la encuesta y mira cómo cada modalidad se coloca en el plano y arrastra a los individuos que la eligieron**
>
> Marcas qué preguntas de la encuesta entran al análisis y el laboratorio dibuja las modalidades y los 500 individuos en el plano 1-2, con la inercia total $(K-Q)/Q$ y los valores propios. Eliges una modalidad: se resaltan las personas que la eligieron y su baricentro, que está sobre la recta que une el centro con la modalidad, más cerca del centro. ¿Cómo cambia el plano al agregar la edad? ¿Qué pregunta casi no mueve el eje 1?
>
> Marca las preguntas que entran al análisis (al menos dos). El laboratorio arma la tabla disyuntiva de los 500 residentes, calcula el análisis de correspondencias en el navegador (valores propios por Jacobi) y dibuja las modalidades (cuadrados rotulados) y los individuos (puntos pequeños). Elige una modalidad, o toca un cuadrado: se resaltan los individuos que la eligieron, y el aro marca su baricentro. Por las fórmulas de transición, el baricentro de esos individuos es la coordenada de la modalidad multiplicada por la raíz del valor propio: está en la misma dirección y más cerca del centro. Los puntos se apilan porque hay muchos individuos con las mismas respuestas.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/08-correspondencias-multiples.html#08-lab-1

Cuando hay dos preguntas el análisis de la tabla de indicadoras es el de la tabla de contingencia. Con tres o más se pierde esa lectura de «tabla de doble entrada», pero se conserva todo lo demás, que es lo que sigue.

## La tabla disyuntiva completa y la tabla de Burt

Se numeran las modalidades de todas las preguntas de $1$ a $K$ ($K=18$) y cada una se vuelve una **variable indicadora** (*indicator variable*, que vale 1 si la persona la eligió y 0 si no). Juntas forman la matriz $Z_D$ de $n$ filas y $K$ columnas.

**Definición 8.2** (tabla disyuntiva completa). La **tabla disyuntiva completa** (*complete disjunctive table*) $Z_D$ tiene $z_{ij}=1$ si la persona $i$ eligió la modalidad $j$ y $z_{ij}=0$ si no. Cada pregunta $q$ ocupa un grupo de $K_q$ columnas, y por estar completa y ser disyuntiva cumple: en cada grupo, la fila tiene exactamente un 1.

Se escriben $n_j=\sum_i z_{ij}$ la frecuencia de la modalidad $j$ y $p_j=n_j/n$ su frecuencia relativa. Como cada persona elige una modalidad por pregunta, cada fila de $Z_D$ suma $Q$, el total de la tabla es $nQ$ y la suma de las $p_j$ de una misma pregunta es 1:

$$
\sum_{j}z_{ij}=Q,\qquad \sum_{i,j}z_{ij}=nQ,\qquad \sum_{j\in q}p_j=1 .\tag{8.1}
$$

*Diagrama: **La tabla disyuntiva de cinco encuestados.** Las respuestas de las cinco primeras personas de la encuesta a tres preguntas (región, tiempo y satisfacción) como una tabla de ceros y unos: cada fila suma 3 y cada grupo de tres columnas tiene un solo 1 por fila. La fila inferior da las frecuencias de las modalidades.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/08-correspondencias-multiples.html#08-diagrama-3))

La segunda tabla es la que se obtiene al multiplicar $Z_D$ por sí misma.

**Definición 8.3** (tabla de Burt). La **tabla de Burt** (*Burt table*) es la matriz $K\times K$

$$
B=Z_D^{\top}Z_D,\qquad b_{jj'}=\sum_i z_{ij}z_{ij'}=\#\{\text{personas que eligieron } j \text{ y } j'\}.\tag{8.2}
$$

Escrita por bloques, la tabla de Burt tiene un bloque por cada par de preguntas $(q,q')$: el bloque de región por medio es **la tabla de contingencia** de esas dos preguntas, la de arriba ($3\times6$). Los bloques de la diagonal ($q=q'$) son diagonales, porque nadie elige dos modalidades de una misma pregunta: su diagonal son las frecuencias $n_j$. El total es $\sum_{jj'}b_{jj'}=\mathbf 1^{\top}Z_D^{\top}Z_D\mathbf1=(Q\,\mathbf 1_n)^{\top}(Q\,\mathbf1_n)=nQ^2=12\,500$, y cada fila $j$ suma $Qn_j$.

*Diagrama: **La tabla de Burt.** La matriz $B=Z_D^{\top}Z_D$ de $18\times18$ por bloques (5 preguntas con 3, 6, 3, 3 y 3 modalidades). Los bloques de la diagonal son diagonales; los demás son las tablas de contingencia de cada par de preguntas. A la derecha, el bloque región por medio con sus números.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/08-correspondencias-multiples.html#08-diagrama-4))

> **Laboratorio interactivo: De la tabla disyuntiva completa a la de Burt: marca las respuestas de cinco encuestados y mira cómo se arman las dos tablas, celda por celda**
>
> Cinco personas responden tres preguntas (región, tiempo y satisfacción). Cambias sus respuestas y el laboratorio arma $Z_D$ y $B=Z_D^{\top}Z_D$ celda por celda; tocas una celda de $B$ y se resaltan, en $Z_D$, las personas que la suman. Primero predices cuánto vale la celda (Norte, baja). ¿Por qué los bloques de la diagonal de $B$ tienen ceros fuera de su diagonal, y los demás bloques no?
>
> **Tabla disyuntiva completa** Z_D (una fila por persona, una columna por modalidad, un 1 donde respondió) y su **tabla de Burt** B = Z_DᵀZ_D. Las cinco personas empiezan con las primeras cinco respuestas reales de la encuesta (región, tiempo y satisfacción); cámbialas y mira cómo se rehacen las tablas. En la de Burt, toca una celda: se resaltan, en Z_D, las personas que la suman. Los bloques de la diagonal son diagonales (cada persona elige una sola modalidad de una pregunta) y los de fuera de la diagonal son las tablas de contingencia de cada par de preguntas.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/08-correspondencias-multiples.html#08-lab-3

Los dos análisis, el de $Z_D$ (con $n$ filas, una por persona) y el de $B$ (con $K$ filas, una por modalidad), están relacionados de forma exacta. Para demostrarlo hace falta primero decir qué análisis se hace sobre $Z_D$.

## El análisis de correspondencias múltiples como un análisis general ponderado

El ACM es **el análisis de correspondencias del [cap. 7](https://aaramirez.github.io/mate-multivariante/07-correspondencias-binarias.html) aplicado a $Z_D$**, tratando las personas como filas y las modalidades como columnas, sin cambiar nada. Las frecuencias relativas, las masas y el centro son:

$$
P=\frac{Z_D}{nQ},\qquad r_i=\frac1n,\qquad c_j=\frac{n_j}{nQ}=\frac{p_j}{Q},\qquad \sum_jc_j=1 .\tag{8.3}
$$

Cada persona pesa lo mismo, $1/n$; cada modalidad pesa su frecuencia dividida entre $Q$ (el total de respuestas es $nQ$). El perfil de la persona $i$ es $z_i/Q$ (sus $Q$ respuestas con peso $1/Q$ cada una) y el centro de la nube es el vector $c$. Con la tripleta $(X,M,D)=(D_r^{-1}P-\mathbf1c^{\top},\,D_c^{-1},\,D_r)$ del cap. 7 y la descomposición en valores singulares (*singular value decomposition*, SVD) del [cap. 2](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html) se obtienen valores propios $\lambda_1\ge\lambda_2\ge\cdots$, coordenadas principales $G$ de las modalidades y $F$ de las personas, con las mismas fórmulas de transición.

*Diagrama: **La tripleta del ACM.** Los individuos son 500 puntos de $\mathbb R^{18}$ con masa $1/n$; las modalidades, 18 puntos de $\mathbb R^{500}$ con masa $n_j/(nQ)$. La métrica es la $\chi^2$ del cap. 7. Abajo, la distancia entre dos personas que difieren en una pregunta: más grande si la modalidad en que difieren es rara.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/08-correspondencias-multiples.html#08-diagrama-5))

Dos consecuencias de la métrica $\chi^2$ y de las masas valen la pena escribirlas, porque explican todo lo que sale del análisis.

**Proposición 8.4** (las distancias en el ACM). Con las masas de [(8.3)](https://aaramirez.github.io/mate-multivariante/08-correspondencias-multiples.html#eq:mv08-masas) y la distancia $\chi^2$, la distancia al cuadrado entre dos personas $i$ e $i'$ es

$$
d^2(i,i')=\frac nQ\sum_{j=1}^{K}\frac{(z_{ij}-z_{i'j})^2}{n_j},\tag{8.4}
$$

y la distancia al cuadrado de la modalidad $j$ al centro de gravedad es $d^2(j,\text{centro})=1/p_j-1$.

**Demostración · [Proposición 8.4](https://aaramirez.github.io/mate-multivariante/08-correspondencias-multiples.html#mv08-prop-dist).** La métrica es $D_c^{-1}$ y el perfil de $i$ es $z_i/Q$. Entonces $d^2(i,i')=\sum_j\frac1{c_j}\bigl(\frac{z_{ij}}Q-\frac{z_{i'j}}Q\bigr)^2=\sum_j\frac{nQ}{n_j}\frac{(z_{ij}-z_{i'j})^2}{Q^2}=\frac nQ\sum_j\frac{(z_{ij}-z_{i'j})^2}{n_j}$. Para la modalidad $j$, el perfil columna es $z_{\cdot j}/n_j$ y el centro es $r=\mathbf 1/n$; la métrica entre filas es $D_r^{-1}=nI$. Como $z_{ij}$ vale 1 en $n_j$ personas y 0 en $n-n_j$,

$$
\sum_i n\Bigl(\frac{z_{ij}}{n_j}-\frac1n\Bigr)^2=n\Bigl[n_j\Bigl(\frac1{n_j}-\frac1n\Bigr)^2+\frac{n-n_j}{n^2}\Bigr]=n\,\frac{1-p_j}{n_j}\bigl[(1-p_j)+p_j\bigr]=\frac{1-p_j}{p_j}=\frac1{p_j}-1 .
$$

∎

Si dos personas difieren en una sola pregunta, una en la modalidad $j$ y otra en la $j'$, hay solo dos columnas con diferencia (cada una al cuadrado vale 1) y

$$
d^2(i,i')=\frac nQ\Bigl(\frac1{n_j}+\frac1{n_{j'}}\Bigr).\tag{8.5}
$$

Entre una persona que va en moto (39 personas en la encuesta) y otra que va en bus (191) la distancia al cuadrado es $\frac{500}5\bigl(\frac1{39}+\frac1{191}\bigr)=3{,}09$; entre una que va en bus y una que va a pie (85), $1{,}70$. **Cuanto más rara la modalidad en que difieren, más lejos quedan.** Es la distancia $\chi^2$ del [cap. 1](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html) y del cap. 7, que da más peso a lo raro. Esa propiedad, que en el cap. 7 era la equivalencia distribucional, aquí tiene su lado delicado: se retoma en la sección 5.

Las **fórmulas de transición** del cap. 7, escritas con las masas del ACM, dicen:

$$
G_{jk}=\frac1{\sqrt{\lambda_k}}\sum_i\frac{z_{ij}}{n_j}\,F_{ik},\qquad F_{ik}=\frac1{\sqrt{\lambda_k}}\sum_j\frac{z_{ij}}Q\,G_{jk}.\tag{8.6}
$$

La primera dice que **cada modalidad es el baricentro de las personas que la eligieron**, ensanchado por $1/\sqrt{\lambda_k}$; la segunda, que cada persona es el baricentro de las $Q$ modalidades que eligió, ensanchado por $1/\sqrt{\lambda_k}$. Por la primera, el baricentro de las personas que eligieron la modalidad $j$ está en $\sqrt{\lambda_k}\,G_{jk}$: en la misma dirección que la modalidad, pero más cerca del centro, porque $\sqrt{\lambda_k}<1$. Es lo que muestra el laboratorio 1.

Queda la relación con la tabla de Burt.

**Teorema 8.5** (disyuntiva y Burt). El análisis de correspondencias de la tabla de Burt $B$ tiene los mismos ejes que el análisis de $Z_D$, con valores propios $\lambda_k^{B}=\lambda_k^2$, y las coordenadas principales de las modalidades en el análisis de $B$ son $\sqrt{\lambda_k}$ veces las del análisis de $Z_D$.

**Demostración · [Teorema 8.5](https://aaramirez.github.io/mate-multivariante/08-correspondencias-multiples.html#mv08-teo-burt).** Sea $S$ la matriz de residuos estandarizados del análisis de $Z_D$, de modo que $S=D_r^{-1/2}(P-rc^{\top})D_c^{-1/2}$, y sea $S=U\Sigma V^{\top}$ su SVD (cap. 2), con $\lambda_k=\sigma_k^2$. Se calcula $S^{\top}S$. Como $D_r^{-1}=nI$ y $D_r^{-1}r=\mathbf1$,

$$
(P-rc^{\top})^{\top}D_r^{-1}(P-rc^{\top})=nP^{\top}P-c\,\mathbf1^{\top}P-P^{\top}\mathbf1\,c^{\top}+c\,(r^{\top}D_r^{-1}r)\,c^{\top}=nP^{\top}P-cc^{\top},
$$

porque $\mathbf1^{\top}P=c^{\top}$ y $r^{\top}D_r^{-1}r=\mathbf1^{\top}r=1$. Pero $nP^{\top}P=n\,Z_D^{\top}Z_D/(nQ)^2=B/(nQ^2)$, que es la tabla de frecuencias relativas $P_B$ de la tabla de Burt (suma 1 porque el total es $nQ^2$). Sus márgenes son $c$ (cada fila $j$ de $B$ suma $Qn_j$, es decir $Qn_j/(nQ^2)=c_j$), y por simetría los de filas y columnas coinciden. Entonces

$$
S^{\top}S=D_c^{-1/2}\bigl(P_B-cc^{\top}\bigr)D_c^{-1/2}=S_B,
$$

que es precisamente la matriz de residuos estandarizados del análisis de $B$ (con masas $c$ en filas y columnas). $S_B=V\Sigma^2V^{\top}$ es simétrica y semidefinida positiva; sus valores singulares son $\sigma_k^2=\lambda_k$ y los vectores singulares son los mismos $V$. Los valores propios del análisis de $B$ son los valores singulares de $S_B$ al cuadrado: $\lambda_k^2$. Y las coordenadas principales de las modalidades en $B$ son $D_c^{-1/2}V\Sigma^2$, contra $D_c^{-1/2}V\Sigma$ en $Z_D$: el factor $\sigma_k=\sqrt{\lambda_k}$ en cada eje.

∎

Con los datos de la encuesta, los valores propios del análisis de $Z_D$ son $0{,}4617$; $0{,}2957$; $0{,}2461$; $0{,}2375$; $0{,}2187$; $0{,}2060\dots$ y los de $B$ son $0{,}2132$; $0{,}0874$; $0{,}0606$; $0{,}0564$; $0{,}0478$; $0{,}0424\dots$, que son los cuadrados. La inercia total de $B$ es $\sum\lambda_k^2=0{,}64744$, no $(K-Q)/Q$: la inercia de $B$ no es la de la sección siguiente. Por eso los programas ofrecen el análisis de $Z_D$ como estándar y la tabla de Burt como alternativa, y por eso **solo los ejes, no las tasas de inercia** (*inertia rates*, el porcentaje de la inercia total que explica cada eje), son los mismos.

*Diagrama: **Disyuntiva y Burt.** A la izquierda, los seis primeros valores propios del análisis de $Z_D$ (suma $2{,}6$ en los 13 no nulos). A la derecha, los de la tabla de Burt, que son sus cuadrados (suma $0{,}6474$). Los ejes son los mismos; las tasas de inercia no.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/08-correspondencias-multiples.html#08-diagrama-6))

## Inercia de cada pregunta y de cada modalidad

Los valores propios suman la inercia total. La del ACM sale de una cuenta cerrada que no depende de los datos más que a través de los números de modalidades.

**Teorema 8.6** (inercia del análisis de correspondencias múltiples). La inercia de la modalidad $j$ es $(1-p_j)/Q$, la de la pregunta $q$ con $K_q$ modalidades es $(K_q-1)/Q$ y la total es

$$
\sum_k\lambda_k=\frac{K-Q}{Q}.\tag{8.7}
$$

**Demostración · [Teorema 8.6](https://aaramirez.github.io/mate-multivariante/08-correspondencias-multiples.html#mv08-teo-inercia).** La inercia total es $\chi^2/N$ de la tabla $Z_D$ con total $N=nQ$ (cap. 7): $\sum_{i,j}\frac{(p_{ij}-r_ic_j)^2}{r_ic_j}$, con $p_{ij}=z_{ij}/(nQ)$ y $r_ic_j=n_j/(n^2Q)$. Se suma por columna $j$. Las $n_j$ personas con $z_{ij}=1$ dan $p_{ij}-r_ic_j=\frac{1-p_j}{nQ}$, y cada una aporta $\frac{(1-p_j)^2}{n^2Q^2}\cdot\frac{n^2Q}{n_j}=\frac{(1-p_j)^2}{Qn_j}$; en total, $\frac{(1-p_j)^2}Q$. Las $n-n_j$ personas con $z_{ij}=0$ dan $p_{ij}-r_ic_j=-\frac{n_j}{n^2Q}$, y cada una aporta $\frac{n_j^2}{n^4Q^2}\cdot\frac{n^2Q}{n_j}=\frac{n_j}{n^2Q}$; en total, $\frac{(n-n_j)n_j}{n^2Q}=\frac{p_j(1-p_j)}Q$. La columna $j$ aporta

$$
\frac{(1-p_j)^2+p_j(1-p_j)}Q=\frac{1-p_j}Q .
$$

Para una pregunta, $\sum_{j\in q}\frac{1-p_j}Q=\frac{K_q-1}Q$ porque $\sum_{j\in q}p_j=1$, y sumando las preguntas, $\sum_q\frac{K_q-1}Q=\frac{K-Q}Q$.

∎

Con la encuesta: $(18-5)/5=2{,}6$. Cada pregunta aporta $(K_q-1)/5$: región, tiempo, satisfacción y edad $0{,}4$ cada una (tienen tres modalidades) y el medio $1{,}0$ (seis modalidades): $0{,}4\cdot4+1{,}0=2{,}6$. La inercia de una modalidad es chica cuando es frecuente (satisfacción baja, $0{,}1144$; tiempo de 20 a 40, $0{,}108$) y grande cuando es rara (bicicleta, $0{,}1864$; moto, $0{,}1844$; metro, $0{,}1836$), pero **siempre menor que $1/Q=0{,}2$**. Se ve en la figura: el aporte de una modalidad crece al disminuir su frecuencia y se acerca, sin llegar, a $1/Q$.

*Diagrama: **La inercia por modalidad y por pregunta.** Cada barra es $(1-p_j)/Q$ de una modalidad; debajo, la suma por pregunta, $(K_q-1)/Q$. La del medio de transporte (6 modalidades) es $1{,}0$ y las otras cuatro, con 3 modalidades, $0{,}4$; la suma es $2{,}6$.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/08-correspondencias-multiples.html#08-diagrama-7))

Una consecuencia incómoda es que **una pregunta con muchas modalidades pesa más** en el análisis simplemente por tener más: el medio, con seis opciones, aporta 1,0 de los 2,6; las otras cuatro, 0,4 cada una. Es un efecto de cómo se codificó la pregunta, no de lo que diga.

### Cómo se lee el plano

Los valores propios y las coordenadas de las modalidades salen del mismo cálculo. Con la encuesta, el eje 1 se arma con el tiempo de viaje, la satisfacción y el medio, y la edad y la región casi no lo tocan.

*Diagrama: **El plano 1-2 de las 18 modalidades.** Eje 1 (17,8 % bruto): a la izquierda tiempo menor de 20 minutos, satisfacción alta y a pie; a la derecha, tiempo mayor de 40, satisfacción baja y bus. Eje 2 (11,4 %): arriba auto, satisfacción media y tiempo de 20 a 40; abajo a pie y los extremos del tiempo. Región y edad quedan cerca del centro.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/08-correspondencias-multiples.html#08-diagrama-8))

La **contribución** (*contribution*) de una modalidad al eje $k$ es $c_jG_{jk}^2/\lambda_k$ (cap. 7) y la de una **pregunta** es la suma de las de sus modalidades. En el eje 1 el tiempo aporta 35,3 %, el medio 31,7 %, la satisfacción 31,3 %, la edad 1,0 % y la región 0,7 %. En el eje 2, el tiempo 39,4 %, el medio 31,6 %, la satisfacción 19,8 %, la edad 5,8 % y la región 3,5 %. La lectura: el eje 1 es el eje del **trayecto**, de lo corto, satisfactorio y a pie (a la izquierda: tiempo menor de 20 minutos con $-1{,}478$, a pie con $-1{,}403$, satisfacción alta con $-1{,}197$) a lo largo, insatisfactorio y en bus (tiempo mayor de 40 con $1{,}028$, bus con $0{,}837$, satisfacción baja con $0{,}832$). El eje 2 separa el medio punto (20 a 40 minutos, satisfacción media y auto, con $0{,}824$; $0{,}881$ y $0{,}966$) de los extremos. Región y edad casi no estructuran las respuestas.

Las personas se leen igual que las modalidades: cada una queda cerca de las modalidades que eligió, por la segunda fórmula de [(8.6)](https://aaramirez.github.io/mate-multivariante/08-correspondencias-multiples.html#eq:mv08-transicion). Y la **calidad de representación** (*quality of representation*) $\cos^2$ de cada modalidad en el plano se calcula como en el cap. 7: el tiempo menor de 20 minutos se ve bien ($0{,}78$) y la región casi nada ($0{,}047$, $0{,}057$ y $0{,}000$ para Norte, Centro y Sur).

## Modalidades raras y la corrección de las tasas de inercia

Dos problemas del ACM nacen de lo mismo: la inercia de la tabla $Z_D$ incluye mucho «relleno» que no es información.

### Las modalidades raras

Por [(8.5)](https://aaramirez.github.io/mate-multivariante/08-correspondencias-multiples.html#eq:mv08-dist-una) y la distancia al centro $1/p_j-1$, una modalidad rara queda **muy lejos del centro**: la bicicleta (34 personas) a $13{,}71$; la moto (39) a $11{,}82$; el metro (41) a $11{,}20$; el bus (191), en cambio, a $1{,}62$. Y toda la gente que la eligió queda lejos con ella.

*Diagrama: **Distancia al centro y frecuencia.** Las 18 modalidades sobre la curva $1/p-1$. Las raras (bicicleta, moto, metro) quedan arriba a la izquierda; las frecuentes (bus, tiempo de 20 a 40), abajo a la derecha.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/08-correspondencias-multiples.html#08-diagrama-9))

La intuición diría que lo que está muy lejos **domina el primer eje**. En la encuesta no ocurre así, y hay una razón exacta. La inercia de la modalidad, $(1-p_j)/Q$, es la suma de lo que aporta a todos los ejes, $c_jG_{jk}^2$ para $k=1,2,\dots$, así que su contribución al eje $k$ cumple

$$
\frac{c_jG_{jk}^2}{\lambda_k}\le\frac{1-p_j}{Q\,\lambda_k}\le\frac{0{,}2}{\lambda_k}.\tag{8.8}
$$

La masa chica compensa la distancia grande. En el eje 1, con $\lambda_1=0{,}46$, la cota ya es holgada (a lo más $0{,}2/0{,}46\approx43$ %) y en la práctica la modalidad rara aporta 3 % o menos. En un eje tardío, con $\lambda_k\approx0{,}2$, la cota llega a casi todo el eje: ahí sí puede pesar. Lo que se observa es esto. En la encuesta, la bicicleta y la moto no están en el eje 1 ni en el 2: son los extremos del eje 3 ($-2{,}014$ y $1{,}745$) y aportan 22,4 % y 19,3 % de su inercia, y el resto lo ponen la región (30,7 %) y la edad (20,2 %), de modo que **no es un eje propio**. Si se hace aún más rara (se les quita a la mayoría de los que la usan), el eje 1 sigue siendo el del tiempo, la satisfacción y el medio, y la contribución de la modalidad crece en un eje más tardío, con coordenadas enormes: con dos personas, la distancia al cuadrado al centro es $500/2-1=249$. En el cálculo de referencia (semilla 2026), la moto con 4 personas llega a 46 % del eje 7 y el metro, con 41 personas, ya pone 34 % del eje 5 (50 % con 4 personas); en el eje 1, 3 % o menos. La cifra exacta cambia con las personas que se quitan, pero no el eje donde cae.

> **Laboratorio interactivo: Haz rara una modalidad y mira en qué eje crece su contribución: nunca en el primero, y el metro casi se lleva un eje tardío**
>
> Eliges una modalidad (por ejemplo la moto) y vas quitando a las personas que la eligieron, que pasan a la modalidad más frecuente de su pregunta (de moto a bus). El laboratorio recalcula el análisis completo, dibuja el plano de los ejes que elijas, la contribución de la modalidad a cada eje y la curva $1/p-1$. ¿Domina el eje 1? ¿En qué eje es mayor su contribución al quedar con 4 personas? Compara la moto con el metro: ¿cuál se acerca más a un eje propio? ¿Cuál es entonces su distancia al centro?
>
> A los residentes que eligieron la modalidad se les va quitando la respuesta: la fracción que no se queda pasa, en orden sorteado con la semilla de la lectura, a la modalidad más frecuente de la misma pregunta (por ejemplo, de moto a bus), de modo que la encuesta sigue teniendo 500 personas y las demás modalidades casi no cambian. Se recalcula todo el análisis. La distancia al cuadrado de una modalidad al centro es 1/p − 1, con p su frecuencia: cuanto más rara, más lejos. Mira dos cosas: cómo se va hacia afuera (gráfica de arriba), en qué eje es mayor su contribución (barras), y compara la moto con el metro: su contribución a un eje nunca pasa de (1 − p)/(Qλ), así que el eje 1 no puede ser suyo. Pasa el ratón o toca un punto para ver su nombre.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/08-correspondencias-multiples.html#08-lab-2

El efecto práctico es el que se ve: **una o dos modalidades con muy pocas personas** pueden llevarse una parte grande de un eje tardío (a veces la mitad), y los ejes siguientes se atrasan, sin que eso diga nada de los demás. La práctica habitual es **agrupar** las modalidades raras con alguna cercana (aquí, bicicleta con a pie, o metro con bus), o excluirlas del cálculo marcándolas como **suplementarias** (*supplementary*, puntos que se proyectan sin intervenir en el cálculo de los ejes). Agrupar no es inocente: cambia la partición de la pregunta, pero es lo que se hace.

### Por qué las tasas de inercia salen tan bajas

Con la encuesta, los valores propios son $0{,}4617$; $0{,}2957$; $0{,}2461$; $0{,}2375$; $0{,}2187$; $0{,}2060\dots$ y las tasas $\lambda_k/2{,}6$ del primer plano son $17{,}76$ % y $11{,}37$ %: sumados, $29{,}13$ %. Parece un análisis de poco valor. No lo es: el denominador, $2{,}6$, **está inflado**.

La razón se ve con dos preguntas ($Q=2$). Entonces los valores propios del ACM vienen en parejas simétricas $\lambda=(1\pm\sqrt\mu)/2$, donde $\mu$ son los del análisis de la tabla de contingencia (con la encuesta, región por medio, $\mu_1=0{,}05348$ y $\lambda_1=0{,}6156$).

**Proposición 8.7** (el caso de dos preguntas). Con $Q=2$, si $\mu_k$ son los valores propios del análisis de correspondencias de la tabla de contingencia $N$ de las dos preguntas, los del ACM son $\lambda=(1\pm\sqrt{\mu_k})/2$ (más un $1/2$ por cada dimensión sobrante).

**Demostración · [Proposición 8.7](https://aaramirez.github.io/mate-multivariante/08-correspondencias-multiples.html#mv08-prop-q2).** La tabla de Burt es $B=\begin{pmatrix}D_1&N\\N^{\top}&D_2\end{pmatrix}$, con $D_1$ y $D_2$ las diagonales de frecuencias de cada pregunta, y $D=\operatorname{diag}(D_1,D_2)$. Por la demostración del teorema de Burt, los $\lambda_k$ son los valores propios de $S_B=D_c^{-1/2}(P_B-cc^{\top})D_c^{-1/2}$. Como $D_c=D/(nQ)$ y $P_B=B/(nQ^2)$, el primer término es $T=D^{-1/2}BD^{-1/2}/Q$, y restar $cc^{\top}$ solo quita su valor propio trivial $1$. Con $Q=2$,

$$
T=\frac12\begin{pmatrix}I&A\\A^{\top}&I\end{pmatrix}=\frac12\Bigl(I+\begin{pmatrix}0&A\\A^{\top}&0\end{pmatrix}\Bigr),\qquad A=D_1^{-1/2}ND_2^{-1/2}.
$$

La matriz de bloques $\begin{pmatrix}0&A\\A^{\top}&0\end{pmatrix}$ tiene valores propios $\pm\sigma$, con $\sigma$ los valores singulares de $A$, y ceros. Uno de los $\sigma$ vale 1 (es el trivial) y los demás son los valores singulares de los residuos estandarizados de $N$ (cap. 7), es decir $\sigma_k=\sqrt{\mu_k}$. Por tanto los valores propios de $T$ son $(1\pm\sqrt{\mu_k})/2$ y $1/2$ para los ceros.

∎

La mitad de esos valores, los de $(1-\sqrt\mu)/2<1/2$, no dicen nada que no diga su pareja: son **relleno de la codificación**. Con $Q$ preguntas pasa algo parecido: los valores propios menores que $1/Q$ (la media de los no nulos, $(K-Q)/Q\big/(K-Q)=1/Q$) son relleno.

**Definición 8.8** (corrección de Benzécri). La **corrección de Benzécri** (*Benzécri correction*) conserva solo los ejes con $\lambda_k>1/Q$ y les pone un valor propio ajustado. Para esos ejes, el valor propio corregido es

$$
\tilde\lambda_k=\Bigl(\frac Q{Q-1}\Bigl(\lambda_k-\frac1Q\Bigr)\Bigr)^2,\tag{8.9}
$$

y la tasa corregida de inercia es $\tilde\tau_k=\tilde\lambda_k\Big/\sum_{l:\,\lambda_l>1/Q}\tilde\lambda_l$. Los ejes con $\lambda_k\le1/Q$ se descartan.

La fórmula se enuncia sin demostrar. Se comprueba en el caso de dos preguntas, donde $\tilde\lambda=4(\lambda-1/2)^2=4\bigl(\sqrt\mu/2\bigr)^2=\mu$: la corrección devuelve exactamente los valores propios del análisis de correspondencias de la tabla de contingencia, y los ejes de relleno desaparecen. Con la encuesta de cinco preguntas, $1/Q=0{,}2$ y seis valores propios lo superan:

$$
\begin{aligned}
\tilde\lambda_1&=\bigl(\tfrac54(0{,}4617-0{,}2)\bigr)^2=0{,}1071,\\
\tilde\lambda_2&=\bigl(\tfrac54(0{,}2957-0{,}2)\bigr)^2=0{,}0143,\;\dots
\end{aligned}
$$

con suma $0{,}12747$ y tasas corregidas $83{,}98$ %; $11{,}23$ %; $2{,}60$ %; $1{,}72$ %; $0{,}43$ % y $0{,}04$ %. El primer plano pasa de $29{,}13$ % a $95{,}21$ %. **Los datos no cambiaron; cambió el denominador.**

*Diagrama: **Tasas brutas y corregidas.** A la izquierda, los ocho primeros valores propios con la línea $1/Q=0{,}2$ (seis la superan). A la derecha, el porcentaje de inercia por eje en bruto y con la corrección de Benzécri: el eje 1 pasa de $17{,}76$ % a $83{,}98$ %.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/08-correspondencias-multiples.html#08-diagrama-10))

> **Laboratorio interactivo: La corrección de las tasas de inercia: mira las tasas brutas y corregidas lado a lado y por qué las brutas subestiman lo que explica el primer eje**
>
> Eliges las preguntas que entran y el laboratorio muestra, lado a lado, el porcentaje de inercia de cada eje en bruto y con la corrección de Benzécri, y los valores propios frente al umbral $1/Q$. Con dos preguntas, los valores corregidos coinciden con los del análisis de correspondencias de su tabla de contingencia. Primero predices cuánto explica el eje 1 corregido con las cinco preguntas, y luego lo revelas.
>
> Marca las preguntas (al menos dos). Las tasas brutas dividen cada valor propio entre la inercia total (K − Q)/Q, y esa inercia incluye muchos ejes «de relleno» que la codificación disyuntiva crea. Benzécri se queda con los valores propios mayores que la media 1/Q, los corrige con ((Q/(Q − 1))(λ − 1/Q))² y divide entre la suma de los corregidos. Con dos preguntas, los valores propios corregidos son exactamente los del análisis de correspondencias de su tabla de contingencia (cap. 7): el laboratorio los calcula aparte y los compara.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/08-correspondencias-multiples.html#08-lab-4

Otra corrección, la de Greenacre, ajusta el denominador de otra manera: lo reemplaza por el promedio de la inercia de los bloques fuera de la diagonal de $B$, y da $67{,}20$ % para el eje 1. Ambas coinciden en lo importante: **las tasas brutas del ACM no son un buen criterio de cuántos ejes retener**, y la lectura se hace sobre las tasas corregidas o sobre los valores propios por encima de $1/Q$.

Hay que tener cuidado en un último punto: el número de valores propios no nulos es $K-Q$ (aquí 13), no $K$. Las $K$ columnas de $Z_D$ cumplen $Q$ relaciones (los $Q$ grupos suman un vector de unos), así que el rango de la tabla es a lo más $K-Q+1$ y, al centrar, uno menos: $K-Q$.

### Práctica (en la terminal): Corre el análisis de correspondencias múltiples de la encuesta con NumPy y `prince.MCA`, y con `FactoMineR::MCA` en R. Qué observar: que las primeras tasas de inercia son bajas y por qué la corrección de Benzécri las hace más legibles

Vas a armar la tabla disyuntiva de la encuesta, calcular el análisis de correspondencias a mano con NumPy (como en el cap. 7, sobre $Z_D$), las tasas brutas y corregidas, la inercia por pregunta, la tabla de Burt y sus valores propios, y dibujar el plano 1-2. Trabaja en la carpeta `multivariante` del [cap. 1](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html), con el entorno activado; si llegaste directo a este capítulo, esa carpeta se crea allí. Los datos se descargan con `curl` (en Windows se llama `curl.exe` y viene con Windows 10 y 11):

```
# Windows
cd $HOME\multivariante
.venv\Scripts\activate
$D = "https://aaramirez.github.io/mate-multivariante/datos"
curl.exe -O "$D/ciudades.py"
curl.exe -O "$D/encuesta.csv"

# macOS y Linux
cd ~/multivariante
source .venv/bin/activate
D=https://aaramirez.github.io/mate-multivariante/datos
curl -O $D/ciudades.py
curl -O $D/encuesta.csv
```

1. En Python. Guarda este programa como `mca.py` en la carpeta. La última parte usa `prince` si está instalado (`pip install prince`) y, si no, avisa.

```
"""Análisis de correspondencias múltiples de la encuesta de 500 residentes (cap. 8), a mano con NumPy y, si está instalado, con prince.
Uso: python mca.py   (en la carpeta multivariante, con el entorno activado; escribe mca.png)"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from ciudades import encuesta

enc = encuesta()                                   # 500 filas, 5 preguntas
Q = enc.shape[1]
Z = pd.get_dummies(enc).astype(float)              # tabla disyuntiva completa: 500 × K
K = Z.shape[1]
print(f"n = {len(enc)}  Q = {Q}  K = {K}  inercia total (K - Q)/Q = {(K - Q) / Q:.4f}")

# 1. el análisis de correspondencias de la disyuntiva
n = Z.to_numpy().sum()                             # n × Q
P = Z.to_numpy() / n
r, c = P.sum(1), P.sum(0)
S = (P - np.outer(r, c)) / np.sqrt(np.outer(r, c))
U, s, Vt = np.linalg.svd(S, full_matrices=False)
lam = s ** 2
print("suma de valores propios:", lam.sum().round(4), "  no nulos:", (lam > 1e-9).sum())
G = (Vt.T * s) / np.sqrt(c)[:, None]               # coordenadas principales de las modalidades
F = (U * s) / np.sqrt(r)[:, None]                  # y de los individuos
# el signo de cada eje es arbitrario: se fija con tiempo_<20 negativo en el eje 1, auto positivo en el 2 y moto positiva en el 3
for k, (nom, signo) in enumerate([("tiempo_<20", -1), ("medio_auto", 1), ("medio_moto", 1)]):
    cambio = signo * np.sign(G[list(Z.columns).index(nom), k])
    G[:, k] *= cambio
    F[:, k] *= cambio

# 2. tasas brutas y corrección de Benzécri
bruta = 100 * lam / lam.sum()
ok = lam > 1 / Q
cor = np.where(ok, (Q / (Q - 1) * (lam - 1 / Q)) ** 2, 0.0)
benz = 100 * cor / cor.sum()
print("\nvalor propio  bruta (%)  Benzécri (%)")
for k in range(6):
    print(f"  {lam[k]:.4f}     {bruta[k]:6.2f}     {benz[k]:6.2f}")
print(f"ejes con lambda > 1/Q = {1 / Q:.1f}: {ok.sum()}")

# 3. inercia de cada pregunta: (K_q - 1)/Q, y su contribución al eje 1
ctr = c[:, None] * G ** 2 / lam                    # contribución de cada modalidad a cada eje
for q in enc.columns:
    cols = [j for j, nom in enumerate(Z.columns) if nom.startswith(q + "_")]
    print(f"{q:12s} inercia {(len(cols) - 1) / Q:.2f}   contribución al eje 1: {100 * ctr[cols, 0].sum():5.1f} %")

# 3b. coordenadas principales y contribución (%) de cada modalidad a los ejes 1, 2 y 3
print("\nmodalidad             coord. 1  coord. 2  coord. 3   ctr 1   ctr 2   ctr 3")
for j, nom in enumerate(Z.columns):
    print(f"{nom:20s} {G[j, 0]:8.3f}  {G[j, 1]:8.3f}  {G[j, 2]:8.3f}  {100 * ctr[j, 0]:6.1f}  {100 * ctr[j, 1]:6.1f}  {100 * ctr[j, 2]:6.1f}")

# 4. la tabla de Burt y sus valores propios (los de la disyuntiva al cuadrado)
B = Z.to_numpy().T @ Z.to_numpy()
Pb = B / B.sum()
rb = Pb.sum(1)
Sb = (Pb - np.outer(rb, rb)) / np.sqrt(np.outer(rb, rb))
lam_burt = np.linalg.svd(Sb, compute_uv=False) ** 2
print("\nBurt: total", int(B.sum()), "= n Q^2 =", len(enc) * Q ** 2)
print("valores propios de Burt:", lam_burt[:4].round(5), " lam^2:", (lam[:4] ** 2).round(5))

# 5. con prince, si está instalado (pip install prince)
try:
    import prince
    m = prince.MCA(n_components=5, one_hot=True, correction=None, random_state=2026).fit(enc)
    print("\nprince, valores propios:", np.round(m.eigenvalues_[:4], 4))
except ImportError:
    print("\nprince no está instalado: instálalo con `pip install prince` para repetir el cálculo.")

# 6. el plano 1-2 de las modalidades
fig, ax = plt.subplots(figsize=(8, 6))
colores = dict(zip(enc.columns, ["tab:orange", "black", "tab:blue", "tab:green", "tab:gray"]))
for j, nom in enumerate(Z.columns):
    q = nom.split("_")[0]
    ax.scatter(G[j, 0], G[j, 1], marker="s", c=colores[q])
    ax.annotate(nom.replace("_", " = ", 1), (G[j, 0], G[j, 1]), textcoords="offset points", xytext=(5, 4), fontsize=8)
ax.axhline(0, color="gray", lw=0.6)
ax.axvline(0, color="gray", lw=0.6)
ax.set_xlabel(f"Eje 1 ({bruta[0]:.1f} % bruto; {benz[0]:.1f} % corregido)")
ax.set_ylabel(f"Eje 2 ({bruta[1]:.1f} % bruto; {benz[1]:.1f} % corregido)")
plt.tight_layout()
plt.savefig("mca.png", dpi=120)
plt.show()
```

```
python mca.py
```

2. En R, el mismo análisis con `FactoMineR`. Guarda este guion como `mca.R`. Corre con R instalado (`install.packages("FactoMineR")` una sola vez) o en [webR](https://webr.r-wasm.org/latest/), el R del navegador: instala el paquete con `webr::install("FactoMineR")` y pega el guion.

```
# Análisis de correspondencias múltiples de la encuesta de 500 residentes con FactoMineR (cap. 8 de Análisis multivariante)
library(FactoMineR)
e <- read.csv("https://aaramirez.github.io/mate-multivariante/datos/encuesta.csv", stringsAsFactors = TRUE)
res <- MCA(e, ncp = 13, graph = FALSE)              # 13 = K - Q ejes no nulos
print(round(res$eig[1:6, ], 3))                        # valores propios, % bruto y acumulado
l <- res$eig[, 1]; Q <- ncol(e)
cor <- ifelse(l > 1 / Q, (Q / (Q - 1) * (l - 1 / Q))^2, 0)
cat("Benzécri (%):", round(100 * cor[1:6] / sum(cor), 2), "\n")
print(round(res$var$coord[, 1:2], 3))                  # modalidades, ejes 1 y 2
print(round(res$var$contrib[, 1], 1))                  # contribución de las modalidades al eje 1
plot(res, invisible = "ind", title = "Modalidades de la encuesta")
```

```
Rscript mca.R
```

**Qué observar:** Python imprime $n=500$, $Q=5$, $K=18$ y la inercia total $2{,}6$, y la suma de los valores propios da lo mismo con 13 no nulos. La tasa bruta del eje 1 es $17{,}76$ %, la del eje 2 es $11{,}37$ %, y con la corrección de Benzécri son $83{,}98$ % y $11{,}23$ %. Los seis valores propios por encima de $1/Q=0{,}2$ son los únicos que la corrección conserva. La inercia por pregunta es $0{,}40$ (región, tiempo, satisfacción y edad) y $1{,}00$ (medio): suman $2{,}6$. La contribución al eje 1 es de 35,3 % para el tiempo, 31,7 % para el medio y 31,3 % para la satisfacción, y 1,0 % y 0,7 % para edad y región. Los valores propios de la tabla de Burt son los cuadrados ($0{,}21321$, $0{,}08744$, …) y el total es $12\,500=nQ^2$. Si `prince` está instalado, sus valores propios coinciden. El programa también imprime las coordenadas de las 18 modalidades en los ejes 1 a 3 y su contribución: el signo de cada eje es arbitrario y el programa lo fija con el tiempo menor de 20 minutos negativo en el eje 1 ($-1{,}478$; a pie $-1{,}403$; satisfacción alta $-1{,}197$), el auto positivo en el 2 ($0{,}966$) y la moto positiva en el 3 ($1{,}745$; la bicicleta, $-2{,}014$, aporta 22,4 % y la moto 19,3 %). R da los mismos valores propios y las mismas contribuciones, pero el signo de un eje puede salir invertido (a pie $1{,}403$ en lugar de $-1{,}403$): los ejes están definidos salvo signo.

## Ejercicios

**Ejercicio 8.1** ★☆☆. Tres personas responden dos preguntas: $A$ (opciones $a_1,a_2$) y $B$ (opciones $b_1,b_2,b_3$). Las respuestas son $(a_1,b_2)$, $(a_2,b_1)$ y $(a_1,b_3)$. Escribe $Z_D$, las frecuencias $n_j$, el total de la tabla y la tabla de Burt.

**Pista.** Cinco columnas: $a_1,a_2,b_1,b_2,b_3$. Cada fila suma $Q=2$, y $B=Z_D^{\top}Z_D$.

**Solución.** $Z_D=\begin{pmatrix}1&0&0&1&0\\0&1&1&0&0\\1&0&0&0&1\end{pmatrix}$. Frecuencias $n=(2,1,1,1,1)$; total $nQ=3\cdot2=6$. $B=Z_D^{\top}Z_D$ tiene en la diagonal $(2,1,1,1,1)$; fuera de la diagonal, $b_{a_1b_2}=1$, $b_{a_1b_3}=1$ y $b_{a_2b_1}=1$, y el resto 0 (el bloque de $A$ por $B$, en las columnas $b_1,b_2,b_3$, es $\begin{pmatrix}0&1&1\\1&0&0\end{pmatrix}$). Total de $B$: $nQ^2=12$.

**Ejercicio 8.2** ★☆☆. Una encuesta tiene $Q=4$ preguntas con $2$, $3$, $3$ y $4$ modalidades. Calcula la inercia total, la de cada pregunta y el número máximo de valores propios no nulos.

**Pista.** Usa [(8.7)](https://aaramirez.github.io/mate-multivariante/08-correspondencias-multiples.html#eq:mv08-inercia) con $K=12$.

**Solución.** $K=12$, inercia total $(12-4)/4=2$. Por pregunta, $(K_q-1)/Q=1/4,\,2/4,\,2/4,\,3/4$, que suman $8/4=2$. Hay a lo más $K-Q=8$ valores propios no nulos.

**Ejercicio 8.3** ★☆☆. Una modalidad de una encuesta con $Q=5$ preguntas es elegida por el 10 % de las personas. Calcula su distancia al cuadrado al centro, su inercia y compárala con $1/Q$.

**Pista.** $d^2=1/p-1$ y la inercia es $(1-p)/Q$.

**Solución.** $d^2=1/0{,}1-1=9$; la inercia es $0{,}9/5=0{,}18$, algo menor que $1/Q=0{,}2$. Lejos del centro, pero con poca masa: la inercia casi no pasa de $1/Q$ por muy rara que sea.

**Ejercicio 8.4** ★★☆. Con $Q=4$, los valores propios del ACM son $0{,}5$; $0{,}3$; $0{,}2$ y $0{,}1$. Calcula los valores propios corregidos y las tasas de Benzécri, y compáralas con las brutas.

**Pista.** El umbral es $1/Q=0{,}25$; solo pasan los dos primeros.

**Solución.** $\tilde\lambda_1=\bigl(\tfrac43(0{,}5-0{,}25)\bigr)^2=0{,}1111$ y $\tilde\lambda_2=\bigl(\tfrac43(0{,}05)\bigr)^2=0{,}00444$. Suma $0{,}11556$; tasas corregidas $96{,}15$ % y $3{,}85$ %. Las brutas (suma $1{,}1$) son $45{,}5$ % y $27{,}3$ %: la corrección concentra en el primer eje lo que el denominador diluía.

**Ejercicio 8.5** ★★☆. Con $Q=2$, el análisis de correspondencias de la tabla de contingencia tiene un valor propio $\mu_1=0{,}64$. Calcula el $\lambda_1$ del ACM correspondiente y comprueba que la corrección de Benzécri devuelve $\mu_1$.

**Pista.** Usa $\lambda=(1+\sqrt\mu)/2$ y [(8.9)](https://aaramirez.github.io/mate-multivariante/08-correspondencias-multiples.html#eq:mv08-benzecri) con $Q=2$.

**Solución.** $\lambda_1=(1+0{,}8)/2=0{,}9$. Corregido: $\tilde\lambda_1=\bigl(2(0{,}9-0{,}5)\bigr)^2=0{,}8^2=0{,}64=\mu_1$.

**Ejercicio 8.6** ★★☆. Demuestra que la distancia al cuadrado entre dos personas que difieren en dos preguntas (en $j,j'$ la primera y en $k,k'$ la segunda) es $\frac nQ\bigl(\frac1{n_j}+\frac1{n_{j'}}+\frac1{n_k}+\frac1{n_{k'}}\bigr)$.

**Pista.** Usa [(8.4)](https://aaramirez.github.io/mate-multivariante/08-correspondencias-multiples.html#eq:mv08-dist-ind): solo hay cuatro columnas con diferencia, y cada una vale $\pm1$.

**Solución.** La persona $i$ tiene unos en $j$ y $k$; la $i'$, en $j'$ y $k'$. Las diferencias $z_{ij}-z_{i'j}$ valen $\pm1$ en exactamente las cuatro columnas $j,j',k,k'$ y cero en el resto. Sustituyendo en [(8.4)](https://aaramirez.github.io/mate-multivariante/08-correspondencias-multiples.html#eq:mv08-dist-ind), $d^2=\frac nQ\sum\frac1{n_\cdot}$ sobre esas cuatro columnas.

**Ejercicio 8.7** ★★★. Demuestra que los márgenes de la tabla de Burt, divididos entre su total, son las masas $c_j$ del análisis de $Z_D$, y que el total de $B$ es $nQ^2$.

**Pista.** $B\mathbf1=Z_D^{\top}Z_D\mathbf1$ y $Z_D\mathbf1=Q\mathbf1_n$.

**Solución.** $B\mathbf1=Z_D^{\top}(Z_D\mathbf1)=Q\,Z_D^{\top}\mathbf1_n=Q\,(n_j)_j$. El total es $\mathbf1^{\top}B\mathbf1=Q\sum_jn_j=Q\cdot nQ=nQ^2$. Dividido: $Qn_j/(nQ^2)=n_j/(nQ)=c_j$. Como $B$ es simétrica, filas y columnas tienen las mismas masas.

**Ejercicio 8.8** ★★★. Demuestra que el baricentro de las personas que eligieron la modalidad $j$ (en el espacio de las coordenadas $F_{\cdot k}$) está en $\sqrt{\lambda_k}\,G_{jk}$, y que por tanto las personas de una modalidad se amontonan cerca de ella pero más cerca del centro.

**Pista.** Usa la primera fórmula de [(8.6)](https://aaramirez.github.io/mate-multivariante/08-correspondencias-multiples.html#eq:mv08-transicion) y que el baricentro es $\sum_i(z_{ij}/n_j)F_{ik}$.

**Solución.** El baricentro de esas $n_j$ personas, con pesos iguales, es $\sum_i\frac{z_{ij}}{n_j}F_{ik}$. Por la primera fórmula de [(8.6)](https://aaramirez.github.io/mate-multivariante/08-correspondencias-multiples.html#eq:mv08-transicion) esa suma vale $\sqrt{\lambda_k}\,G_{jk}$. Como $\lambda_k<1$, queda más cerca del centro que la modalidad: la modalidad es el baricentro ensanchado por $1/\sqrt{\lambda_k}$.

## Con la IA

### Prompt para la IA: Revisa mi análisis de correspondencias múltiples

```
Te paso mi encuesta (preguntas, modalidades y frecuencias de cada una), los valores propios con las tasas brutas, el plano 1-2 con las modalidades y el código. Revisa, en orden: si hay modalidades con muy pocas personas (menos del 5 %) que estén ocupando un eje entero; si el número de modalidades de cada pregunta está inflando el peso de alguna; si las tasas de inercia que reporto son las brutas o las corregidas (Benzécri o Greenacre) y cuántos ejes superan 1/Q; si leo bien las modalidades como baricentros de las personas que las eligieron; y qué agruparías o pondrías como suplementario. No me des el análisis rehecho: dime qué verificar y por qué.
```

## La idea clave

Las correspondencias múltiples tratan cada modalidad como una variable indicadora y vuelven al mismo ajuste de siempre.

## Pruébate

### Pruébate

- **¿Qué es la tabla disyuntiva completa?**
  Respuesta: La tabla de personas por modalidades, con un 1 donde la persona eligió esa modalidad y 0 en las demás; cada fila suma $Q$.
- **¿Qué es la tabla de Burt y qué contiene?**
  Respuesta: $B=Z_D^{\top}Z_D$: las tablas de contingencia de cada par de preguntas, con las frecuencias de las modalidades en la diagonal.
- **¿Cuánto vale la inercia total del ACM?**
  Respuesta: $(K-Q)/Q$: con la encuesta, $(18-5)/5=2{,}6$; la de cada pregunta es $(K_q-1)/Q$.
- **¿Qué relación hay entre el análisis de $Z_D$ y el de $B$?**
  Respuesta: Mismos ejes; los valores propios de $B$ son los de $Z_D$ al cuadrado.
- **¿Por qué una modalidad rara queda lejos del centro?**
  Respuesta: Porque su distancia al cuadrado al centro es $1/p-1$; en la encuesta, la bicicleta está a 13,71.
- **¿Por qué las tasas brutas son bajas y qué hace Benzécri?**
  Respuesta: Porque el total 2,6 incluye ejes de relleno; Benzécri retiene los $\lambda>1/Q$ y los corrige: el eje 1 pasa de 17,76 % a 83,98 %.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es el análisis de correspondencias conjunto (*joint correspondence analysis*) y por qué ajusta mejor los bloques fuera de la diagonal de la tabla de Burt?
   Pista: busca «joint correspondence analysis Greenacre».
2. ¿Cómo se agregan variables o individuos suplementarios en el ACM sin cambiar los ejes?
   Pista: busca «supplementary variables multiple correspondence analysis».
3. ¿Qué es el ACM específico (*specific MCA*) y por qué se usa con modalidades raras o «sin respuesta»?
   Pista: busca «specific multiple correspondence analysis Le Roux Rouanet».
4. ¿Cómo se combina un ACM con una clasificación de personas para hacer tipologías?
   Pista: busca «MCA followed by hierarchical clustering on principal components».
5. ¿Cómo se prueba la estabilidad de los ejes del ACM con remuestreo (*bootstrap*)?
   Pista: busca «bootstrap multiple correspondence analysis confidence ellipses».

## Para saber más

### Para saber más

- [Multiple correspondence analysis](https://en.wikipedia.org/wiki/Multiple_correspondence_analysis) · definición y fórmulas, en inglés
- [Correspondence analysis](https://en.wikipedia.org/wiki/Correspondence_analysis) · el caso de dos variables, en inglés
- [FactoMineR](http://factominer.free.fr/) · el paquete de R con MCA y la documentación del método
- [prince](https://maxhalford.github.io/prince/) · análisis factorial en Python, incluido el ACM
- [webR](https://webr.r-wasm.org/latest/) · R en el navegador, sin instalar nada
