---
titulo: "Análisis de correspondencias binarias"
curso: "Análisis multivariante"
posicion: "Capítulo 07 de 11"
url: https://aaramirez.github.io/mate-multivariante/07-correspondencias-binarias.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Análisis de correspondencias binarias

*La encuesta de movilidad de las 60 ciudades cuenta cuántas personas van al trabajo a pie, en bicicleta, en bus, en metro, en auto o en moto: una tabla de $60\times6$ con $20\,142$ personas. La prueba $\chi^2$ de Pearson dice que las ciudades no se parecen en cómo se mueven ($\chi^2=8\,849{,}95$ con 295 grados de libertad), pero no dice **cómo**. El análisis de correspondencias lo dice: reparte esa misma cifra, dividida entre $n$ (la inercia total, $0{,}43938$), en ejes. El primero, con 62,29 %, lo arma el metro: las 9 ciudades que lo tienen quedan a un lado del mapa y las otras 51 al otro. El segundo, con 15,51 %, opone el auto a la moto. Este capítulo deriva el método de la tripleta del cap. 2, demuestra que la distancia $\chi^2$ es la que hace que partir una categoría en dos iguales no cambie el mapa, que la inercia es $\chi^2/n$, y que cada ciudad es el baricentro de los medios.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-multivariante/07-correspondencias-binarias.html.

El material de Matemática está en proceso de curado: puede tener errores.

Hasta el [cap. 6](https://aaramirez.github.io/mate-multivariante/06-analisis-factorial.html) las tablas eran de medidas: 60 ciudades por 15 indicadores, cada celda un número con unidad. Pero mucha información llega como **conteos**: de las 20 142 personas que respondieron la encuesta de movilidad, cuántas, en cada ciudad, van al trabajo a pie, en bicicleta, en bus, en metro, en auto y en moto. Una tabla así se llama **tabla de contingencia** (*contingency table*), y la prueba $\chi^2$ de Pearson de [Inferencia estadística](https://aaramirez.github.io/mate-inferencia/09-tablas-de-contingencia-y-ajuste.html) responde si las filas se parecen o no. El **análisis de correspondencias** (*correspondence analysis*, AC) responde lo que viene después: cuáles filas se parecen, en qué se distinguen, y qué columnas las separan. Lo creó Jean-Paul Benzécri y su escuela en Francia en los años sesenta, para tablas de frecuencias de lingüística, y hoy se usa donde haya una tabla de cuentas: estudios de mercado, ecología, arqueología, textos.

**Observación 7.1** (La tabla de transporte). $N$ es la tabla de $m=60$ ciudades por $q=6$ medios (`a_pie`, `bicicleta`, `bus`, `metro`, `auto`, `moto`), con $n_{ij}$ personas que en la ciudad $i$ usan el medio $j$ para ir al trabajo y $n=20\,142$ en total. Las ciudades sin metro tienen 0 en esa columna. Los totales por medio son $4\,265$ a pie, $1\,357$ en bicicleta, $6\,926$ en bus, $988$ en metro, $5\,029$ en auto y $1\,577$ en moto. Cada ciudad tiene entre 245 (Yaguar) y 428 (La Capital) personas encuestadas. En este capítulo se escribe $P=N/n$ para las frecuencias relativas $p_{ij}$ Ojo con la notación: el [cap. 1](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html) escribió $f_{ij}$, $f_{i\cdot}$ y $f_{\cdot j}$ para las frecuencias y los márgenes; aquí son $p_{ij}$, $r_i$ y $c_j$ (las masas de filas y de columnas), porque $F$ se reserva para las coordenadas de las ciudades.

*Diagrama: **El análisis de correspondencias desde la tabla.** Seis pasos: la tabla $N$, las frecuencias relativas y las masas, los residuos estandarizados $S$ (cuya suma de cuadrados es $\chi^2/n$), la descomposición en valores singulares (*singular value decomposition*, SVD) de $S$, las coordenadas principales y las ayudas a la interpretación. A la derecha, el valor que toma cada paso con la tabla de transporte.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/07-correspondencias-binarias.html#07-diagrama-1))

## El análisis general ponderado aplicado a una tabla de frecuencias

> **Imagínalo así.** Dos ciudades piden pasteles: una pide 400 y otra 40. Si comparamos los pedidos tal cual, la primera «es» diez veces más grande en todo, y no aprendemos nada de qué le gusta a cada una. Lo útil es comparar **proporciones**: de cada 100 pasteles, cuántos de chocolate, cuántos de fresa. Y como al comparar una proporción grande con otra grande una diferencia de dos puntos es ruido, pero entre dos proporciones pequeñas puede ser muchísimo, la comparación debe pesar cada sabor según lo raro que es. Esas dos ideas, trabajar con proporciones y pesar por rareza, son todo el análisis de correspondencias.

Con la tabla de transporte no sirve aplicar el **análisis de componentes principales** (*principal component analysis*, ACP) del [cap. 4](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html) a las cuentas: La Capital tiene 428 encuestados y Yaguar 245, y las diferencias de tamaño taparían las de hábito. Se divide cada fila entre su total y se obtiene su **perfil fila** (*row profile*), la distribución de los viajes de esa ciudad entre los seis medios. Los del [cap. 1](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html) ya aparecieron, en el orden a pie, bicicleta, bus, metro, auto y moto:

$$
\begin{aligned}
\text{La Capital: }&(0{,}042;\,0{,}058;\,0{,}196;\,0{,}383;\,0{,}308;\,0{,}012),\\
\text{Cardonal: }&(0{,}346;\,0{,}020;\,0{,}325;\,0;\,0{,}176;\,0{,}132).
\end{aligned}
$$

Para que el cálculo sea el del análisis general del [cap. 2](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html) hay que decir cuál es la tripleta $(X,M,D)$. Se escriben $r_i=n_{i\cdot}/n$ la **masa** (*mass*) de la ciudad $i$ (su peso en la tabla), $c_j=n_{\cdot j}/n$ la del medio $j$, $D_r=\operatorname{diag}(r_i)$ y $D_c=\operatorname{diag}(c_j)$. El vector $c=(c_1,\dots,c_J)$ es el **perfil medio** (*average profile*): la distribución de los viajes de toda la encuesta, la de la ciudad «promedio».

**Definición 7.2** (el análisis de la nube de filas). La nube de filas es la tripleta $(X,M,D)$ con

$$
X=D_r^{-1}P-\mathbf 1c^\top,\qquad M=D_c^{-1},\qquad D=D_r ,\tag{7.1}
$$

es decir: la fila $i$ de $X$ es el perfil de la ciudad $i$ **centrado** en el perfil medio, la métrica es la que divide cada coordenada entre la masa del medio (la distancia $\chi^2$ de la sección 3) y los pesos de las filas son sus masas.

**Proposición 7.3** (la matriz de residuos estandarizados). La matriz $D^{1/2}XM^{1/2}$ que el cap. 2 diagonaliza es

$$
S=D_r^{-1/2}\bigl(P-rc^\top\bigr)D_c^{-1/2},\qquad S_{ij}=\frac{p_{ij}-r_ic_j}{\sqrt{r_ic_j}} .\tag{7.2}
$$

**Demostración · [Proposición 7.3](https://aaramirez.github.io/mate-multivariante/07-correspondencias-binarias.html#mv07-prop-s).** Es una multiplicación: $D_r^{1/2}\bigl(D_r^{-1}P-\mathbf 1c^\top\bigr)D_c^{-1/2}=D_r^{-1/2}P\,D_c^{-1/2}-D_r^{1/2}\mathbf 1c^\top D_c^{-1/2}$, y como $D_r^{1/2}\mathbf 1=D_r^{-1/2}r$, el segundo término es $D_r^{-1/2}rc^\top D_c^{-1/2}$. Se saca el factor común. La entrada $(i,j)$ es $(p_{ij}-r_ic_j)/\sqrt{r_ic_j}$. $\blacksquare$

∎

Los $S_{ij}$ se llaman **residuos estandarizados** (*standardized residuals*): $r_ic_j$ es la frecuencia que tendría la celda si la ciudad $i$ y el medio $j$ fueran independientes, y $S_{ij}$ mide cuánto se aparta, en unidades de $\sqrt{r_ic_j}$. El cap. 2 dice que toda la información del análisis está en la descomposición en valores singulares $S=U\Sigma V^\top$ (ver [Álgebra lineal avanzada](https://aaramirez.github.io/mate-algebra-lineal-avanzada/12-valores-singulares.html)): los valores propios $\lambda_k=\sigma_k^2$ son la inercia de cada eje y el resto es álgebra. Casi todo lo que sigue ya estaba en ese capítulo; lo nuevo es lo que la tabla de frecuencias le agrega: qué significan las masas, la métrica y la inercia.

*Diagrama: **Una tabla, dos nubes.** A la izquierda, las 60 ciudades como puntos de $\mathbb R^6$ (aquí proyectados al plano 1-2), con su masa como tamaño y el perfil medio como centro de gravedad. A la derecha, los 6 medios como puntos de $\mathbb R^{60}$, con su masa y el perfil medio de las filas como centro. Las dos nubes tienen la misma inercia y los mismos valores propios.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/07-correspondencias-binarias.html#07-diagrama-2))

## Perfiles fila, perfiles columna y sus nubes de puntos

Un perfil fila tiene sus $q$ coordenadas no negativas y suma 1: es un punto del **símplex** (*simplex*), el conjunto de las distribuciones sobre $q$ categorías. Con $q=3$ el símplex es un triángulo y se dibuja: cada ciudad es un punto cuyas coordenadas baricéntricas son las proporciones de sus viajes. Con $q=6$ vive en un símplex de dimensión 5, que no se ve, y para eso sirve el análisis.

*Diagrama: **El triángulo de perfiles.** Con solo a pie, bus y auto (16 220 viajes), cada ciudad es un punto; el tamaño es su masa. El centro de gravedad, ponderado por las masas, es el perfil medio: 26,3 % a pie, 42,7 % bus y 31,0 % auto.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/07-correspondencias-binarias.html#07-diagrama-3))

**Proposición 7.4** (el centro de gravedad es el perfil medio). El centro de gravedad de la nube de perfiles fila, con pesos $r_i$, es $c$.

**Demostración · [Proposición 7.4](https://aaramirez.github.io/mate-multivariante/07-correspondencias-binarias.html#mv07-prop-g).** La coordenada $j$ del centro es $\sum_ir_i\,(p_{ij}/r_i)=\sum_ip_{ij}=c_j$. $\blacksquare$

∎

Eso es lo que justifica que el análisis **centre** en $c$ (el $-\mathbf 1c^\top$ de la definición): el origen del mapa es la ciudad «promedio», la que usa cada medio en la proporción de toda la encuesta, y un punto está lejos del origen si su perfil se aparta del promedio. Que las filas pesen distinto importa: en el triángulo de la figura, el promedio **simple** de los 60 puntos no cae donde el perfil medio, porque las ciudades con más encuestados deben pesar más.

> **Laboratorio interactivo: Perfiles en el triángulo: con tres medios de transporte, cada ciudad es un punto de un triángulo; mueve sus frecuencias y mira que el centro de gravedad es el perfil medio**
>
> Eliges una ciudad y mueves sus tres conteos (a pie, bus, auto) con deslizadores o tocando el triángulo. La cruz verde es el centro de gravedad ponderado por las masas y es **siempre** el perfil medio de los totales por columna; el aspa naranja es el promedio simple de los puntos, que no coincide. La lectura da el perfil, la masa, la distancia al centro (euclídea y $\chi^2$) y la inercia de la nube. ¿Qué pasa con la cruz verde si dejas la ciudad en el perfil medio? ¿Cuánto se mueve si le subes 300 viajes a la ciudad más grande?
>
> Se dejan solo tres medios (a pie, bus y auto) y cada ciudad queda descrita por las tres proporciones de sus viajes, que suman 1: un punto del triángulo (las coordenadas baricéntricas). Mueve los deslizadores de la ciudad elegida, o toca el triángulo para ponerla donde quieras (conserva su número de viajes). El punto verde, el promedio de todos los perfiles ponderado por la masa de cada ciudad, es siempre el perfil medio de la tabla, el que sale de los totales por columna. El promedio simple (naranja) no coincide: las ciudades chicas pesan igual que las grandes. Pasa el ratón o toca un punto para ver su nombre.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/07-correspondencias-binarias.html#07-lab-4

**La nube de columnas** se construye igual, intercambiando papeles. El **perfil columna** (*column profile*) del medio $j$ es $p_{ij}/c_j$ para $i=1,\dots,60$: cómo se reparte el uso de ese medio entre las ciudades. Son 6 puntos de $\mathbb R^{60}$, con masas $c_j$ y centro de gravedad $r$, el perfil medio de las filas. Del metro, por ejemplo, sabemos que 164 de sus 988 usuarios están en La Capital: $0{,}166$ del perfil columna contra $0{,}0213$ de masa de la ciudad. La simetría es una de las gracias del método: nada obliga a elegir cuál de las dos nubes es «la» nube.

## La distancia χ² y la propiedad de equivalencia distribucional

La propiedad de **equivalencia distribucional** (*distributional equivalence*) viene de la métrica que falta, $M=D_c^{-1}$. La **distancia $\chi^2$** (*chi-squared distance*) entre dos perfiles fila $i$ e $i'$, la que el [cap. 1](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html) definió, es

$$
d^2(i,i')=\sum_{j}\frac1{c_j}\Bigl(\frac{p_{ij}}{r_i}-\frac{p_{i'j}}{r_{i'}}\Bigr)^2 .\tag{7.3}
$$

Es la distancia euclídea de los perfiles con cada coordenada ponderada por $1/c_j$: es la forma cuadrática de la matriz diagonal $M=D_c^{-1}$, y por el cap. 1 es una verdadera distancia. La ponderación hace que una diferencia de dos puntos porcentuales en un medio raro (el metro, $c=0{,}049$) pese más que en uno común (el bus, $c=0{,}344$), igual que la comparación de pasteles de la analogía: se mide la diferencia en proporción a lo esperado. Con las cifras del curso, $d^2(\text{La Capital},\text{Cardonal})=3{,}7544$ y $d=1{,}9376$, mientras que la distancia euclídea de los mismos perfiles es $0{,}5378$: el metro, que en La Capital pesa $0{,}383$ y en Cardonal $0$, ya aporta por sí solo la mayor parte.

**Teorema 7.5** (equivalencia distribucional). Si dos columnas $j$ y $j'$ tienen el mismo perfil columna, es decir $p_{ij}/c_j=p_{ij'}/c_{j'}$ para todo $i$, y se reemplazan por una sola columna $J$ con $p_{iJ}=p_{ij}+p_{ij'}$, las distancias $\chi^2$ entre las filas, y por tanto toda la nube de filas, no cambian. Lo mismo vale, intercambiando papeles, para dos filas con el mismo perfil fila.

**Demostración · [Teorema 7.5](https://aaramirez.github.io/mate-multivariante/07-correspondencias-binarias.html#mv07-equiv).** Sea $q_i=p_{ij}/c_j=p_{ij'}/c_{j'}$ el perfil columna común. Entonces $p_{ij}=q_ic_j$ y $p_{ij'}=q_ic_{j'}$, y la columna fusionada tiene $p_{iJ}=q_i(c_j+c_{j'})=q_ic_J$ con $c_J=c_j+c_{j'}$ (su masa es la suma). Las masas de las filas $r_i$ no cambian. En la suma de [(7.3)](https://aaramirez.github.io/mate-multivariante/07-correspondencias-binarias.html#eq:mv07-d2) solo cambian los sumandos de $j$ y $j'$. Antes valían

$$
\frac1{c_j}\Bigl(q_i\tfrac{c_j}{r_i}-q_{i'}\tfrac{c_j}{r_{i'}}\Bigr)^2+\frac1{c_{j'}}\Bigl(q_i\tfrac{c_{j'}}{r_i}-q_{i'}\tfrac{c_{j'}}{r_{i'}}\Bigr)^2=(c_j+c_{j'})\Bigl(\frac{q_i}{r_i}-\frac{q_{i'}}{r_{i'}}\Bigr)^2 ,
$$

porque el factor $c_j^2/c_j=c_j$ sale de cada paréntesis. Después vale $\frac1{c_J}\bigl(q_i\frac{c_J}{r_i}-q_{i'}\frac{c_J}{r_{i'}}\bigr)^2=c_J\bigl(\frac{q_i}{r_i}-\frac{q_{i'}}{r_{i'}}\bigr)^2$, que es lo mismo. Para las filas se repite el argumento con $r_i$ en vez de $c_j$. $\blacksquare$

∎

Para la tabla de transporte, partir la columna `bus` en «bus 1» y «bus 2» con 30 % y 70 % de cada ciudad deja dos columnas de igual perfil y no cambia ninguna distancia. El sumando que la columna `bus` aportaba a $d^2(\text{La Capital},\text{Cardonal})$ era $0{,}0485$, y los de las dos mitades suman exactamente $0{,}0485$.

*Diagrama: **La equivalencia, con números.** Antes y después de partir `bus` en dos columnas de igual perfil, para La Capital y Cardonal: el sumando de la distancia $\chi^2$ que correspondía a `bus` ($0{,}0485$) es la suma de los dos sumandos nuevos.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/07-correspondencias-binarias.html#07-diagrama-4))

Eso no es un detalle de álgebra: es la razón por la que el método es confiable. Con la distancia euclídea de los conteos, decidir si «bus» es una categoría o dos («bus urbano» y «bus de la empresa») movería el mapa; con la $\chi^2$, **la elección del grado de detalle de una categoría no importa mientras sus subcategorías se comporten igual**, y si se comportan distinto, el análisis lo ve. También explica por qué se pueden agrupar categorías raras sin perder nada cuando se parecen.

> **Laboratorio interactivo: Une dos columnas con el mismo perfil y mira que el mapa no cambia: la equivalencia distribucional en vivo**
>
> Partes una de las columnas de la tabla de transporte en dos mitades y miras el plano de las 60 ciudades y los medios. Primero predices qué hace la inercia total, y luego la revelas con α (la parte de cada ciudad que va a la primera mitad). Con la desigualdad ε en 0 las dos mitades tienen el mismo perfil: los círculos huecos (posiciones originales) y los puntos llenos coinciden y la inercia sigue en $0{,}43938$. Con ε mayor, cada ciudad reparte a su manera y el mapa se mueve. ¿Con qué ε el desplazamiento mayor de una ciudad pasa de $0{,}05$?
>
> Se toma la tabla de transporte de las 60 ciudades y se parte una columna en dos: la ciudad i pone la fracción a_i de esa columna en la primera mitad y el resto en la segunda. Con ε = 0 la fracción es la misma α en todas las ciudades, así que las dos mitades tienen **el mismo perfil**: ya no son dos columnas distintas sino una partida en dos. Con ε > 0 cada ciudad reparte a su manera (con la semilla de la lectura) y las dos mitades dejan de ser equivalentes. Los círculos huecos son las posiciones del análisis original; si los puntos llenos están encima, el mapa no cambió. Pasa el ratón o toca un punto para ver su nombre.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/07-correspondencias-binarias.html#07-lab-1

## La inercia total es la χ² de Pearson dividida por n

La **inercia** (*inertia*) de la nube es la suma de las masas por las distancias al cuadrado al centro de gravedad: $I=\sum_ir_i\,d^2(i,c)$, el análogo de la varianza total. Mide qué tan dispersos están los perfiles respecto del perfil medio, y por tanto cuánto se distinguen las ciudades en cómo se mueven.

**Teorema 7.6** (la inercia total es χ²/n). La inercia total de la nube de filas es

$$
I=\sum_{i,j}\frac{(p_{ij}-r_ic_j)^2}{r_ic_j}=\frac{\chi^2}{n},\tag{7.4}
$$

donde $\chi^2=\sum_{i,j}(n_{ij}-E_{ij})^2/E_{ij}$ es el estadístico de Pearson con $E_{ij}=n_{i\cdot}n_{\cdot j}/n$. La inercia de la nube de columnas es la misma, y $I=\|S\|_F^2=\sum_k\lambda_k$.

**Demostración · [Teorema 7.6](https://aaramirez.github.io/mate-multivariante/07-correspondencias-binarias.html#mv07-inercia).** La distancia de la ciudad $i$ al centro es, por [(7.3)](https://aaramirez.github.io/mate-multivariante/07-correspondencias-binarias.html#eq:mv07-d2) con $c$ como segundo perfil, $d^2(i,c)=\sum_j\frac1{c_j}\bigl(\frac{p_{ij}}{r_i}-c_j\bigr)^2$. Multiplicada por $r_i$:

$$
r_i\,d^2(i,c)=\sum_j\frac{r_i}{c_j}\cdot\frac{(p_{ij}-r_ic_j)^2}{r_i^2}=\sum_j\frac{(p_{ij}-r_ic_j)^2}{r_ic_j}.
$$

Sumando sobre $i$ se tiene la primera igualdad. Para la segunda, $n_{ij}-E_{ij}=n(p_{ij}-r_ic_j)$ y $E_{ij}=nr_ic_j$, así que $\frac{(n_{ij}-E_{ij})^2}{E_{ij}}=n\frac{(p_{ij}-r_ic_j)^2}{r_ic_j}$, y sumando, $\chi^2=nI$. Por último, $I$ es la suma de los cuadrados de las entradas de $S$, y la suma de los cuadrados de las entradas es la traza de $S^\top S$, es decir, la suma de sus valores propios $\lambda_k$ (cap. 2). La nube de columnas tiene por matriz la transpuesta de $S$, que tiene la misma norma de Frobenius. $\blacksquare$

∎

Con la tabla de transporte, $\chi^2=8\,849{,}95$ con $(60-1)(6-1)=295$ grados de libertad (el valor crítico al 5 % es $336{,}06$) e $I=0{,}43938$. La prueba rechaza la independencia de manera abrumadora, pero con 20 142 personas casi cualquier desvío se rechaza, así que la prueba dice poco: la inercia sí dice cuánto. Como la inercia no puede pasar de $\min(m,q)-1=5$ (ejercicio 6), $0{,}43938$ es un $8{,}8$ % de lo posible, y la medida de asociación de Cramér, $\sqrt{I/5}=0{,}296$, la deja en un nivel moderado: hay hábitos distintos, pero no hay dos ciudades que no se parezcan en nada.

*Diagrama: **De dónde sale la inercia.** Cada medio aporta $c_j\,d^2(\text{medio},\text{centro})$. El metro, con solo 4,9 % de los viajes, lleva $0{,}25067$ de los $0{,}43938$ (57,05 %), por estar lejos del perfil medio: $d^2=5{,}11$ contra $0{,}07$ del bus. En unidades de $\chi^2$, 5 049 de las 8 849,95.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/07-correspondencias-binarias.html#07-diagrama-5))

> **Laboratorio interactivo: Inercia y χ²: lleva la tabla hacia la independencia y mira bajar a la vez la inercia total y la χ² de Pearson dividida por n**
>
> Mezclas la tabla observada con la de independencia: $N_t=(1-t)N+tE$. Primero predices la inercia a mitad de camino y luego mueves $t$. El laboratorio calcula la inercia como suma de valores propios (por Jacobi) y el $\chi^2$ de Pearson celda por celda; los dos coinciden en cada $t$. El plano se encoge hacia el centro y una línea marca la $\chi^2$ crítica al 5 % dividida entre $n$. ¿Desde qué $t$ la prueba ya no rechaza la independencia?
>
> La tabla observada N se mezcla con la tabla de independencia E (la que tendría cada celda si las ciudades no se distinguieran por el medio: E_ij = n_i·n_·j/n): N_t = (1 − t)N + tE. Los márgenes no cambian. Para cada t el laboratorio calcula dos cosas por caminos distintos: la inercia total como suma de los valores propios del análisis de correspondencias, y el estadístico χ² de Pearson de N_t celda por celda, dividido entre n. Son el mismo número, y bajan juntos. El plano se dibuja con la escala del análisis original, para que se vea cómo todo el mapa se contrae hacia el centro.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/07-correspondencias-binarias.html#07-lab-3

La inercia se reparte de dos maneras: por **celdas o medios** (la figura anterior: cada columna, o cada ciudad, aporta su parte) y por **ejes**. Los valores propios del análisis son

$$
\lambda_1=0{,}27371,\ \lambda_2=0{,}06817,\ \lambda_3=0{,}05629,\ \lambda_4=0{,}02990,\ \lambda_5=0{,}01130,
$$

que son 62,29 %, 15,51 %, 12,81 %, 6,81 % y 2,57 % de la inercia total. Hay cinco ejes, no seis, porque el rango de $S$ es a lo más $\min(m,q)-1$: $S\sqrt c=0$ y $S^\top\sqrt r=0$ (ver la sección siguiente), y la sexta dirección es la trivial. Multiplicados por $n$, los valores propios son la parte de $\chi^2$ que cada eje explica: el primero, $5\,513$ de las $8\,849{,}95$.

*Diagrama: **Los cinco ejes.** Valores propios, porcentaje de inercia y acumulado: el eje 1 tiene 62,29 % y el plano 1-2 guarda 77,81 %.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/07-correspondencias-binarias.html#07-diagrama-6))

## Análisis en Rᵖ y en Rⁿ, la relación entre los ajustes y la representación simultánea

Hay dos ajustes: el de la nube de las 60 ciudades en $\mathbb R^6$ y el de la nube de los 6 medios en $\mathbb R^{60}$. Por el cap. 2, los dos salen de la **misma** SVD $S=U\Sigma V^\top$, con los mismos $\lambda_k$ y vectores relacionados. Las **coordenadas principales** (*principal coordinates*) de las ciudades y de los medios en el eje $k$ son

$$
F_{ik}=\frac{u_{ik}\sigma_k}{\sqrt{r_i}},\qquad G_{jk}=\frac{v_{jk}\sigma_k}{\sqrt{c_j}},\tag{7.5}
$$

es decir, $F=D_r^{-1/2}U\Sigma$ y $G=D_c^{-1/2}V\Sigma$: se deshace la raíz de la masa que se puso para hacer euclídea la distancia $\chi^2$. Con esas coordenadas, la inercia de la nube en el eje $k$ es $\sum_ir_iF_{ik}^2=\lambda_k=\sum_jc_jG_{jk}^2$.

**Teorema 7.7** (fórmulas de transición del análisis de correspondencias). Para cada eje $k$ con $\lambda_k>0$,

$$
F_{ik}=\frac1{\sqrt{\lambda_k}}\sum_{j}\frac{p_{ij}}{r_i}\,G_{jk},\qquad G_{jk}=\frac1{\sqrt{\lambda_k}}\sum_{i}\frac{p_{ij}}{c_j}\,F_{ik}.\tag{7.6}
$$

Cada ciudad está en el **baricentro** (*barycenter*, el promedio ponderado) de los medios, con los pesos de su perfil, ensanchado por $1/\sqrt{\lambda_k}$; y cada medio, en el de las ciudades que lo usan, con su perfil columna.

**Demostración · [Teorema 7.7](https://aaramirez.github.io/mate-multivariante/07-correspondencias-binarias.html#mv07-transicion).** Primero, $\sqrt c$ está en el núcleo de $S$: $\sum_jS_{ij}\sqrt{c_j}=\frac{1}{\sqrt{r_i}}\sum_j(p_{ij}-r_ic_j)=\frac{r_i-r_i}{\sqrt{r_i}}=0$, y análogamente $S^\top\sqrt r=0$. Los vectores $v_k$ con $\sigma_k>0$ son ortogonales al núcleo, así que $\sum_j\sqrt{c_j}v_{jk}=0$, es decir $\sum_jc_jG_{jk}=0$. De $Sv_k=\sigma_ku_k$ se tiene, fila $i$:

$$
\sigma_ku_{ik}=\sum_j\frac{p_{ij}-r_ic_j}{\sqrt{r_ic_j}}\,v_{jk}=\frac1{\sqrt{r_i}}\sum_j(p_{ij}-r_ic_j)\frac{G_{jk}}{\sigma_k},
$$

porque $v_{jk}=\sqrt{c_j}\,G_{jk}/\sigma_k$ por [(7.5)](https://aaramirez.github.io/mate-multivariante/07-correspondencias-binarias.html#eq:mv07-coord). La parte $-r_i\sum_jc_jG_{jk}$ vale cero, y queda $\sigma_ku_{ik}=\frac{1}{\sigma_k\sqrt{r_i}}\sum_jp_{ij}G_{jk}$. Como $u_{ik}\sigma_k=\sqrt{r_i}F_{ik}$, se despeja $F_{ik}=\frac1{\sigma_k}\sum_j\frac{p_{ij}}{r_i}G_{jk}$. La otra fórmula sale de $S^\top u_k=\sigma_kv_k$ de la misma manera. $\blacksquare$

∎

El factor $1/\sqrt{\lambda_k}$ es mayor que 1 (como los $\lambda_k$ valen menos que 1, ejercicio 6): por eso la nube de filas, en un mapa donde se superponen filas y columnas, parece «más extendida» que la de columnas: las ciudades se salen del baricentro de los medios. En La Capital, con el eje 1: su perfil tiene $0{,}383$ en el metro, cuya coordenada es $2{,}250$, y $0{,}308$ en el auto, que está en $0{,}035$, y así con los demás medios; el baricentro es $0{,}834$, y multiplicado por $1/\sqrt{0{,}27371}=1{,}911$ da $1{,}593$, la coordenada de La Capital. También se ve que **dos filas con el mismo perfil tienen las mismas coordenadas** en todos los ejes, el otro lado de la equivalencia distribucional.

*Diagrama: **La ciudad es el baricentro de los medios.** En el eje 1, el peso de cada medio en el perfil de La Capital (barras) y las coordenadas de los medios (puntos negros) dan el baricentro $0{,}834$; el factor $1/\sqrt{\lambda_1}=1{,}911$ lo lleva a la coordenada $1{,}593$.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/07-correspondencias-binarias.html#07-diagrama-7))

Dibujar ciudades y medios en el mismo plano es la **representación simultánea** (*simultaneous representation*, *symmetric map*). Su lectura correcta pide cuidado: las distancias entre ciudades son $\chi^2$ aproximadas, y entre medios también, pero la distancia entre una ciudad y un medio **no tiene sentido** (son puntos de espacios distintos), y lo que sí vale es la lectura baricéntrica: una ciudad está cerca de los medios que pesan en su perfil. Un mapa **asimétrico** (*asymmetric map*) pone a un conjunto en coordenadas principales y al otro en **coordenadas estándar** (*standard coordinates*, $G_{jk}/\sqrt{\lambda_k}$), y entonces cada ciudad queda exactamente en el baricentro de los medios.

*Diagrama: **El plano principal de la tabla de transporte.** Las 60 ciudades por región y los 6 medios. El eje 1 (62,29 %) lo arma el metro; el eje 2 (15,51 %) opone el auto a la moto.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/07-correspondencias-binarias.html#07-diagrama-8))

La lectura de este plano es la del capítulo: el **eje 1 es el metro**. Los medios van de $-0{,}272$ (a pie) hasta $2{,}250$ (metro), que solo tiene a 9 ciudades a la derecha: Piedra Blanca, Puerto Alba, Solana, Altamira, La Capital, Los Robles, Tres Ríos, Lago Hondo y Sauces, con $F_1$ entre $0{,}41$ y $1{,}59$. Las otras 51, sin metro, quedan entre $-0{,}333$ y $-0{,}088$. El **eje 2 opone el auto** ($0{,}419$; Vista Hermosa, con $60$ % de sus viajes en auto, está en $0{,}775$) **a la moto** ($-0{,}464$; Dunas, con $25$ % de moto, en $-0{,}538$). Las regiones se mezclan: el Norte, el Centro y el Sur tienen perfiles medios parecidos (el Norte usa más la moto, el Sur más el bus), y lo que separa a las ciudades es tener metro, no estar al norte o al sur.

> **Laboratorio interactivo: Cambia las frecuencias de una ciudad y mira cómo se mueve en el mapa respecto de los medios de transporte**
>
> Eliges una ciudad y mueves los conteos de sus seis medios. El análisis de correspondencias se recalcula completo en el navegador, y la ciudad se desplaza desde su posición original (círculo hueco) con una flecha. Prueba con Valle Sereno, una ciudad cercana al origen que no tiene metro: ¿cuántos viajes en metro hacen falta para que se mueva más de una unidad hacia la derecha? ¿Y hacia qué medio se va La Capital si le quitas todos sus viajes en metro?
>
> Cada deslizador es el número de personas de la ciudad elegida que van al trabajo por ese medio (la encuesta de movilidad). Al moverlo se recalcula el análisis de correspondencias completo de la tabla de 60 × 6 en tu navegador, con valores propios por Jacobi, y la ciudad se desplaza hacia los medios que ahora pesan más en su perfil: la flecha va de su posición original a la nueva. Las otras 59 ciudades casi no se mueven: una fila entre 60 mueve poco los ejes. Pruébalo con Valle Sereno, una ciudad «promedio» sin metro, y súbele el metro.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/07-correspondencias-binarias.html#07-lab-2

## Reconstitución de la tabla, calidad de representación y contribuciones

Las coordenadas guardan la tabla entera: se puede **reconstituir** (*reconstitution*) $p_{ij}$ desde $F$ y $G$.

**Teorema 7.8** (reconstitución de la tabla). Con los $K=\min(m,q)-1$ ejes,

$$
p_{ij}=r_ic_j\Bigl(1+\sum_{k=1}^K\frac{F_{ik}G_{jk}}{\sqrt{\lambda_k}}\Bigr),\tag{7.7}
$$

y truncada en $s$ ejes retenidos es la mejor aproximación de rango $s$ de $S$ (Eckart-Young, [cap. 2](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html)), con error de $\chi^2$ igual a $n\sum_{k>s}\lambda_k$.

**Demostración · [Teorema 7.8](https://aaramirez.github.io/mate-multivariante/07-correspondencias-binarias.html#mv07-reconst).** De $S=\sum_k\sigma_ku_kv_k^\top$ y $u_{ik}=\sqrt{r_i}F_{ik}/\sigma_k$, $v_{jk}=\sqrt{c_j}G_{jk}/\sigma_k$ se tiene $S_{ij}=\sqrt{r_ic_j}\sum_kF_{ik}G_{jk}/\sigma_k$. Y de [(7.2)](https://aaramirez.github.io/mate-multivariante/07-correspondencias-binarias.html#eq:mv07-S), $p_{ij}=r_ic_j+\sqrt{r_ic_j}\,S_{ij}$. Se sustituye. La parte de Eckart-Young es el cap. 2: el error de la mejor aproximación de rango $s$ en norma de Frobenius al cuadrado es la suma de los $\sigma_k^2$ descartados, y esa norma es la inercia. $\blacksquare$

∎

La fórmula es la que cierra el círculo: el modelo de independencia, $r_ic_j$, más una corrección que es un producto de coordenadas. Para La Capital (428 personas: 18, 25, 84, 164, 132 y 5 en los seis medios), la reconstitución con 2 ejes da 13, 23, 95, 164, 131 y 3: lo esencial (metro y auto) está, y la inercia sin explicar con 2 ejes es $0{,}09750$, un $22{,}2$ % ($\chi^2=1\,963{,}9$ de $8\,849{,}95$).

*Diagrama: **Reconstruir una ciudad.** El perfil de La Capital con 0, 1 y 2 ejes (con 0 es el perfil medio) y, a la derecha, la inercia que queda sin explicar con $k$ ejes: 0,43938; 0,16567; 0,09750; 0,04121; 0,01130 y 0.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/07-correspondencias-binarias.html#07-diagrama-9))

Dos números dicen **qué tan bien** está representado cada punto, igual que en el ACP del [cap. 4](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html) (la demostración de que suman lo que deben está en el [cap. 2](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html)). La **contribución** (*contribution*) de la ciudad $i$ al eje $k$ es $\mathrm{CTR}_{ik}=r_iF_{ik}^2/\lambda_k$, y la de un medio, $c_jG_{jk}^2/\lambda_k$: suman 100 % en cada eje y dicen quién arma el eje. La **calidad de representación** (*quality of representation*) es $\cos^2_{ik}=F_{ik}^2/d^2(i,c)$: la fracción de la distancia al centro que queda en el eje, y la del plano es la suma de los dos primeros. En el eje 1, el metro contribuye $90{,}7$ %, y entre las ciudades La Capital $19{,}71$ %, Sauces $13{,}02$ %, Puerto Alba $12{,}87$ % y Tres Ríos $10{,}53$ %: las ciudades con más metro arman el eje. Por calidad, el metro está al $99{,}9$ % en el plano y La Capital al $99{,}9$ %; Cardonal, al $59{,}2$ %; Ventisca, al $36{,}7$ %: está cerca del centro y casi nada de su desvío cae en los ejes 1 y 2.

*Diagrama: **Quién arma cada eje y qué se ve en el plano.** Contribuciones de los medios a los ejes 1 y 2 y calidad de su representación en el plano 1-2. La bicicleta casi no pesa en los dos primeros ejes (vive en el tercero: coordenada $-0{,}864$).* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/07-correspondencias-binarias.html#07-diagrama-10))

Tres avisos. Uno: un punto con $\cos^2$ bajo en el plano puede parecer cercano a otro sin serlo (**no se interpretan** posiciones de puntos mal representados). Dos: una contribución alta de un punto solo (como La Capital con $19{,}7$ %) pide mirar el eje sin él, por si lo arma una sola fila. Tres: como la misma inercia se reparte entre pocos ejes cuando hay pocas columnas, los porcentajes de la tabla de transporte son más altos que en tablas de muchas modalidades, el caso del [cap. 8](https://aaramirez.github.io/mate-multivariante/08-correspondencias-multiples.html).

### Práctica (en la terminal): Calcula el análisis de correspondencias a mano con NumPy (SVD de la matriz de residuos estandarizados) y compáralo con `FactoMineR::CA`; comprueba que la inercia total por n es el estadístico χ² de Pearson

Vas a calcular, con la tabla de transporte, la matriz $S$ de [(7.2)](https://aaramirez.github.io/mate-multivariante/07-correspondencias-binarias.html#eq:mv07-S), su SVD, la inercia total y el $\chi^2$ de `scipy.stats.chi2_contingency`, las coordenadas de ciudades y medios, la fórmula de transición y la reconstitución con 2 ejes, y a dibujar el plano 1-2. Después, el mismo análisis en R con `FactoMineR`. Trabaja en la carpeta `multivariante` del [cap. 1](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html), con el entorno activado; si llegaste directo a este capítulo, esa carpeta se crea allí. Los datos se descargan con `curl` (en Windows se llama `curl.exe` y viene con Windows 10 y 11):

```
# Windows
cd $HOME\multivariante
.venv\Scripts\activate
$D = "https://aaramirez.github.io/mate-multivariante/datos"
curl.exe -O "$D/ciudades.py"
curl.exe -O "$D/transporte.csv"

# macOS y Linux
cd ~/multivariante
source .venv/bin/activate
D=https://aaramirez.github.io/mate-multivariante/datos
curl -O $D/ciudades.py
curl -O $D/transporte.csv
```

1. En Python. Guarda este programa como `correspondencias.py` en la carpeta.

```
"""Análisis de correspondencias de la tabla de transporte (60 ciudades × 6 medios), a mano con NumPy (cap. 7).
Uso: python correspondencias.py   (en la carpeta multivariante, con el entorno activado; escribe correspondencias.png)"""
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import chi2_contingency

from ciudades import ciudades, transporte

T = transporte()                       # 60 × 6, con el nombre de la ciudad como índice
N = T.to_numpy(float)
n = N.sum()
P = N / n                              # frecuencias relativas
r, c = P.sum(1), P.sum(0)              # masas de las ciudades y de los medios (perfil medio c)
E = np.outer(r, c)
S = (P - E) / np.sqrt(E)               # residuos estandarizados
U, s, Vt = np.linalg.svd(S, full_matrices=False)
U, s, Vt = U[:, :5], s[:5], Vt[:5]    # el rango es 5: la sexta dirección es la trivial (valor singular 0)
lam = s ** 2                           # valores propios = inercia de cada eje

# 1. la inercia total es chi2 / n
chi2, p, gl, _ = chi2_contingency(N, correction=False)
print(f"n = {n:.0f}   chi2 de Pearson = {chi2:.2f} con {gl} gl (p = {p:.3g})")
print(f"inercia total = suma de lam = {lam.sum():.5f}   chi2 / n = {chi2 / n:.5f}")
print("valores propios:", np.round(lam[:5], 5))
print("porcentajes:    ", np.round(100 * lam[:5] / lam.sum(), 2))

# 2. coordenadas principales (el signo de los ejes es arbitrario: se fija con el metro y el auto positivos)
for k, medio in enumerate(["metro", "auto"]):
    if Vt[k, list(T.columns).index(medio)] < 0:
        U[:, k] *= -1
        Vt[k] *= -1
F = (U * s) / np.sqrt(r)[:, None]      # ciudades
G = (Vt.T * s) / np.sqrt(c)[:, None]   # medios
print("\nmedios (eje 1, eje 2):")
for j, m in enumerate(T.columns):
    print(f"  {m:10s} {G[j, 0]:7.3f} {G[j, 1]:7.3f}")

# 3. las ciudades como baricentros de los medios (fórmula de transición) y la reconstitución con 2 ejes
perfil = P / r[:, None]
F_transicion = (perfil @ G) / s        # F_ik = (1/sqrt(lam_k)) * suma_j perfil_ij G_jk
print("\nmayor diferencia entre F y la fórmula de transición:", np.abs(F - F_transicion).max().round(12))
k = 2
N_k = n * E * (1 + (F[:, :k] / s[:k]) @ G[:, :k].T)
i = list(T.index).index("La Capital")
print("La Capital observada:   ", N[i].astype(int))
print("La Capital con 2 ejes:  ", N_k[i].round(0).astype(int))
print(f"inercia sin explicar con {k} ejes: {lam[k:].sum():.5f}  (chi2 = {n * lam[k:].sum():.1f})")

# 4. el plano 1-2
df = ciudades().set_index("ciudad").loc[T.index]
color = df["region"].map({"Norte": "tab:orange", "Centro": "tab:blue", "Sur": "tab:green"})
fig, ax = plt.subplots(figsize=(8, 5.5))
ax.scatter(F[:, 0], F[:, 1], c=color, s=22, alpha=0.8)
for j, m in enumerate(T.columns):
    ax.scatter(G[j, 0], G[j, 1], marker="s", c="black")
    ax.annotate(m, (G[j, 0], G[j, 1]), textcoords="offset points", xytext=(6, 5))
ax.axhline(0, color="gray", lw=0.6)
ax.axvline(0, color="gray", lw=0.6)
ax.set_xlabel(f"Eje 1 ({100 * lam[0] / lam.sum():.1f} %)")
ax.set_ylabel(f"Eje 2 ({100 * lam[1] / lam.sum():.1f} %)")
plt.tight_layout()
plt.savefig("correspondencias.png", dpi=120)
plt.show()
```

```
python correspondencias.py
```

2. En R, el mismo análisis con `FactoMineR`. Guarda este guion como `correspondencias.R`. Corre con R instalado (`install.packages("FactoMineR")` una sola vez) o en [webR](https://webr.r-wasm.org/latest/), el R del navegador: instala el paquete con `webr::install("FactoMineR")` antes de `library`.

```
# Análisis de correspondencias de la tabla de transporte con FactoMineR (cap. 7 de Análisis multivariante)
library(FactoMineR)
t <- read.csv("https://aaramirez.github.io/mate-multivariante/datos/transporte.csv", row.names = 1)
n <- sum(t)
res <- CA(t, ncp = 5, graph = FALSE)
print(round(res$eig, 3))                               # valores propios, porcentajes y acumulado
chi <- chisq.test(t)$statistic                         # chi2 de Pearson (R avisa si hay frecuencias esperadas bajas)
cat("chi2 =", round(chi, 2), "  chi2 / n =", round(chi / n, 5), "  suma de valores propios =", round(sum(res$eig[, 1]), 5), "\n")
print(round(res$col$coord[, 1:2], 3))                  # medios: coordenadas principales de los ejes 1 y 2
print(round(res$col$contrib[, 1:2], 1))                # contribuciones (%) de los medios a los dos primeros ejes
plot(res, title = "Ciudades y medios de transporte")
```

```
Rscript correspondencias.R
```

**Qué observar:** Python imprime $\chi^2=8\,849{,}95$ con 295 grados de libertad y una inercia total de $0{,}43938$, igual a $\chi^2/n$. Los valores propios son 0,27371; 0,06817; 0,05629; 0,02990 y 0,01130 (62,29 %; 15,51 %; 12,81 %; 6,81 % y 2,57 %). El metro queda en 2,250 del eje 1 y el auto en 0,419 del eje 2, la moto en −0,464. La fórmula de transición reproduce las coordenadas de las ciudades con diferencia 0: la ciudad **es** el baricentro de los medios. La Capital, con 18, 25, 84, 164, 132 y 5 personas por medio, queda reconstituida con 2 ejes como 13, 23, 95, 164, 131 y 3, y la inercia sin explicar es 0,09750 (χ² de 1 963,9). En R, `FactoMineR::CA` da los mismos valores propios, el mismo χ² y las mismas contribuciones (el metro, 90,7 % del eje 1; el auto, 64,2 %, y la moto, 24,7 % del eje 2). Las coordenadas son iguales en valor absoluto, pero con el signo del eje 2 invertido (auto −0,419, moto 0,464): el signo de un eje es arbitrario y no cambia la lectura. En webR el guion tarda unos 50 segundos, por instalar `FactoMineR`. Si `plt.show()` abre una ventana, ciérrala: `correspondencias.png` ya quedó guardado.

> **En la práctica.** **Dónde vive el análisis de correspondencias.** En estudios de mercado, donde una tabla de marcas por atributos que los clientes les asignan se dibuja como «mapa perceptual» (*perceptual map*); en la lingüística de corpus, con palabras por textos; en ecología, donde el análisis de correspondencias (y su versión con variables ambientales, el análisis canónico) ordena sitios por especies, y en arqueología, para ordenar tumbas o capas por los objetos que contienen. Se calcula con `FactoMineR::CA` y `factoextra` en R, con `ade4` y `vegan`, y en Python con `prince.CA` o directamente con NumPy como en la práctica. La tabla de entrada es siempre de **conteos o magnitudes comparables**: el método no tiene sentido con medidas de unidades distintas, para las que se usa el ACP del cap. 4.

## Ejercicios

**Ejercicio 7.1** ★☆☆. La tabla $N=\begin{pmatrix}30&10\\20&40\end{pmatrix}$ tiene $n=100$. Calcula las masas, los perfiles fila, el perfil medio, el estadístico $\chi^2$ y la inercia total.

**Pista.** $E_{ij}=n_{i\cdot}n_{\cdot j}/n$ y la inercia es $\chi^2/n$.

**Solución.** Masas de filas $(0{,}4;\,0{,}6)$ y de columnas $(0{,}5;\,0{,}5)$. Perfiles fila $(0{,}75;\,0{,}25)$ y $(1/3;\,2/3)$, perfil medio $(0{,}5;\,0{,}5)$. Esperados $\begin{pmatrix}20&20\\30&30\end{pmatrix}$ y $\chi^2=\frac{100}{20}+\frac{100}{20}+\frac{100}{30}+\frac{100}{30}=16{,}667$, así que $I=0{,}1667$.

**Ejercicio 7.2** ★☆☆. Con las masas de columna $c=(0{,}4;\,0{,}6)$, calcula la distancia $\chi^2$ al cuadrado entre los perfiles $(0{,}2;\,0{,}8)$ y $(0{,}6;\,0{,}4)$, y compárala con la euclídea.

**Pista.** Cada diferencia al cuadrado se divide entre la masa de su columna.

**Solución.** $d^2=\frac{(0{,}2-0{,}6)^2}{0{,}4}+\frac{(0{,}8-0{,}4)^2}{0{,}6}=0{,}4+0{,}2667=0{,}6667$; la euclídea al cuadrado es $0{,}16+0{,}16=0{,}32$. La $\chi^2$ pesa más la columna de masa $0{,}4$.

**Ejercicio 7.3** ★★☆. Demuestra la equivalencia distribucional para filas: si dos filas $i$ e $i'$ tienen el mismo perfil fila, fusionarlas en una fila de masa $r_i+r_{i'}$ no cambia las distancias entre columnas.

**Pista.** Es la demostración del teorema con $r$ y $c$ intercambiados.

**Solución.** Por la simetría de la tabla, la distancia entre las columnas $j$ y $j'$ es $\sum_i\frac1{r_i}\bigl(\frac{p_{ij}}{c_j}-\frac{p_{ij'}}{c_{j'}}\bigr)^2$. Si $p_{ij}=s_jr_i$ y $p_{i'j}=s_jr_{i'}$ (mismo perfil fila), los dos sumandos de $i$ e $i'$ valen $r_i(s_j/c_j-s_{j'}/c_{j'})^2$ y $r_{i'}(\cdot)^2$, y la fila fusionada, con $p=s_j(r_i+r_{i'})$, aporta $(r_i+r_{i'})(\cdot)^2$: lo mismo.

**Ejercicio 7.4** ★★☆. Con `transporte()`, parte la columna `bus` en dos con 30 % y 70 % en todas las ciudades y calcula la inercia total. Luego usa una fracción que dependa de la ciudad (por ejemplo, 0,2 en las ciudades del Norte y 0,6 en las demás) y compara.

**Pista.** Construye el arreglo con `np.column_stack` y repite el cálculo de la práctica.

**Solución.** Con 30/70 la inercia es $0{,}43938$, igual a la original. Con una fracción que depende de la ciudad, las dos mitades ya no tienen el mismo perfil, la inercia es mayor y las ciudades se mueven en el plano: la partición aportó información.

**Ejercicio 7.5** ★★☆. Demuestra que $I=\sum_{i,j}\dfrac{p_{ij}^2}{r_ic_j}-1$.

**Pista.** Desarrolla $(p_{ij}-r_ic_j)^2$ y usa $\sum p_{ij}=1$.

**Solución.** $\frac{(p_{ij}-r_ic_j)^2}{r_ic_j}=\frac{p_{ij}^2}{r_ic_j}-2p_{ij}+r_ic_j$. Sumando, $\sum2p_{ij}=2$ y $\sum r_ic_j=1$, así que $I=\sum\frac{p_{ij}^2}{r_ic_j}-2+1$.

**Ejercicio 7.6** ★★★. Demuestra que todo valor propio satisface $\lambda_k\le1$ y deduce que la inercia total no pasa de $\min(m,q)-1$, con $m$ filas y $q$ columnas.

**Pista.** Para $v$ unitario ortogonal a $\sqrt c$ escribe $w_j=v_j/\sqrt{c_j}$ y usa la desigualdad de Jensen con los pesos $p_{ij}/r_i$.

**Solución.** Para $v\perp\sqrt c$, $\sum_jc_jw_j=0$ y $\|Sv\|^2=\sum_i\frac1{r_i}\bigl(\sum_jp_{ij}w_j\bigr)^2=\sum_ir_i\bigl(\sum_j\tfrac{p_{ij}}{r_i}w_j\bigr)^2\le\sum_ir_i\sum_j\tfrac{p_{ij}}{r_i}w_j^2=\sum_jc_jw_j^2=\|v\|^2=1$, por Jensen con la distribución $p_{ij}/r_i$. El máximo de $\|Sv\|^2$ es $\lambda_1$, y así $\lambda_1\le1$. Como hay a lo más $\min(\text{filas},\text{columnas})-1$ valores propios no nulos, la inercia (su suma) no pasa de ese número.

**Ejercicio 7.7** ★★☆. Con las cifras del curso, calcula $d^2(i,c)$ de las 60 ciudades, comprueba que $\sum_ir_id^2(i,c)=0{,}43938$ y di cuál es la ciudad más extrema.

**Pista.** Con perfiles `P / r[:, None]` y `((perfil - c) ** 2 / c).sum(1)`.

**Solución.** La más lejana del perfil medio es La Capital con $d^2=2{,}547$, seguida de Puerto Alba ($1{,}815$) y Sauces ($1{,}801$). La más cercana es Cerro Azul ($0{,}0576$). La suma ponderada es $0{,}43938$.

**Ejercicio 7.8** ★★★. Demuestra que si dos ciudades tienen el mismo perfil fila, sus coordenadas coinciden en todos los ejes.

**Pista.** Usa la primera fórmula de [(7.6)](https://aaramirez.github.io/mate-multivariante/07-correspondencias-binarias.html#eq:mv07-transicion).

**Solución.** $F_{ik}=\frac1{\sqrt{\lambda_k}}\sum_j\frac{p_{ij}}{r_i}G_{jk}$ depende de la fila solo por su perfil $p_{ij}/r_i$. Dos filas con el mismo perfil dan la misma suma y la misma coordenada, en cada eje.

## Con la IA

### Prompt para la IA: Revisa el análisis de correspondencias de mi tabla

```
Te paso mi tabla de frecuencias (filas, columnas, total), los valores propios, las coordenadas de las dos primeras dimensiones y el gráfico. Revisa, en orden: si la tabla es de conteos o de magnitudes comparables; si hay filas o columnas con muy pocos casos que dominen un eje (revisa sus contribuciones); si la inercia total concuerda con la χ² dividida por n; cuánta inercia explica el plano que estoy mirando; y qué puntos tienen calidad de representación baja y no deben interpretarse. Después dime qué lectura baricéntrica de las ciudades frente a los medios sostienen los datos y cuál no.
```

## La idea clave

El análisis de correspondencias descompone la χ² de una tabla en ejes, y la distancia χ² hace que agrupar categorías iguales no cambie nada.

## Pruébate

### Pruébate

- **¿Por qué se analizan los perfiles y no las cuentas?**
  Respuesta: Para que el tamaño de cada fila (cuántos encuestados) no tape su hábito; el perfil es una distribución que suma 1.
- **¿Qué es el perfil medio?**
  Respuesta: El centro de gravedad de la nube, el vector de masas de las columnas; es la ciudad «promedio» que usa cada medio como toda la encuesta.
- **¿Por qué la distancia χ² divide entre $c_j$?**
  Respuesta: Para pesar más las diferencias en categorías raras y obtener la equivalencia distribucional.
- **¿Qué vale la inercia total?**
  Respuesta: χ²/n: aquí 8 849,95 / 20 142 = 0,43938.
- **¿Qué dicen las fórmulas de transición?**
  Respuesta: Que cada ciudad es el baricentro de los medios (con su perfil de pesos), ensanchado por $1/\sqrt{\lambda_k}$, y a la inversa.
- **¿Qué arma el eje 1 de la tabla de transporte?**
  Respuesta: El metro (90,7 % de contribución): separa las 9 ciudades que lo tienen de las 51 que no.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es el efecto herradura (*horseshoe*, efecto Guttman) en un plano de correspondencias y cuándo aparece?
   Pista: busca «horseshoe effect correspondence analysis gradient».
2. ¿Qué son los puntos suplementarios (filas o columnas ilustrativas) y cómo se proyectan sin cambiar los ejes?
   Pista: busca «supplementary points correspondence analysis».
3. ¿Qué es el *biplot* de contribuciones (*contribution biplot*) de Greenacre y qué lectura permite que no dan el mapa simétrico ni el asimétrico?
   Pista: busca «contribution biplot correspondence analysis Greenacre».
4. ¿Cómo se prueba si un valor propio es mayor de lo esperado por azar (permutaciones o distribución de Marchenko-Pastur)?
   Pista: busca «significance of dimensions correspondence analysis permutation».
5. ¿Qué es el análisis de correspondencias canónico de ecología y qué agrega a variables ambientales?
   Pista: busca «canonical correspondence analysis ter Braak».

## Para saber más

### Para saber más

- [Correspondence analysis](https://en.wikipedia.org/wiki/Correspondence_analysis) · definición, historia y fórmulas, en inglés
- [Jean-Paul Benzécri](https://en.wikipedia.org/wiki/Jean-Paul_Benz%C3%A9cri) · el creador del método y su escuela, en inglés
- [Pearson's chi-squared test](https://en.wikipedia.org/wiki/Pearson%27s_chi-squared_test) · el estadístico que el análisis descompone, en inglés
- [FactoMineR](http://factominer.free.fr/) · el paquete de R de Husson, Lê y Pagès, con documentación del AC
- [prince](https://maxhalford.github.io/prince/) · análisis factorial en Python, incluido el AC
- [Contingency table](https://en.wikipedia.org/wiki/Contingency_table) · la tabla de frecuencias de dos variables categóricas, en inglés
- [webR](https://webr.r-wasm.org/latest/) · R en el navegador, sin instalar nada
