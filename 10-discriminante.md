---
titulo: "Análisis discriminante y comparación de grupos"
curso: "Análisis multivariante"
posicion: "Capítulo 10 de 11"
url: https://aaramirez.github.io/mate-multivariante/10-discriminante.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Análisis discriminante y comparación de grupos

*Cuarenta ciudades, veinte del Norte y veinte del Sur, y quince indicadores. Cada indicador por separado separa algo: la temperatura tiene un cociente entre la dispersión de los grupos y la de dentro de $5{,}51$, el sol $4{,}30$, la lluvia $4{,}08$ y el transporte público $0{,}001$. Pero la mejor combinación lineal de los quince llega a $9{,}52$, y la regla que sale de ella clasifica sin error las 40 ciudades con las que se ajustó. Dejando una ciudad fuera cada vez, en cambio, se equivoca en 2 de 40 ($0{,}050$). Este capítulo demuestra por qué esa combinación es $W^{-1}(g_1-g_2)$, cómo se generaliza a tres regiones con los valores propios de $W^{-1}B$ ($5{,}660$ y $0{,}584$: $90{,}65\,\%$ y $9{,}35\,\%$), de dónde sale la regla lineal cuando las covarianzas son iguales, qué es la $T^2$ de Hotelling en este contexto y por qué el error que importa es el que se mide con ciudades que el ajuste no vio.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-multivariante/10-discriminante.html.

El material de Matemática está en proceso de curado: puede tener errores.

Hasta el [cap. 9](https://aaramirez.github.io/mate-multivariante/09-conglomerados.html) los grupos eran una incógnita: la tabla de ciudades se partía en $k$ grupos sin saber cuáles eran. Aquí es al revés. Cada ciudad ya trae su región, Norte, Centro o Sur, y la pregunta es otra: **qué combinación de los indicadores separa mejor los grupos conocidos** y **cómo usarla para asignar una ciudad nueva a uno de ellos**. El **análisis discriminante** (*discriminant analysis*) tiene entonces dos caras que conviene no mezclar: la descriptiva (los ejes que distinguen a los grupos, como un análisis de componentes principales (*principal component analysis*, ACP) que mira solo lo que separa) y la predictiva (una regla de clasificación y su error). Fisher las resolvió juntas en 1936 con una sola idea: proyectar sobre una recta y pedir que los grupos queden lejos entre sí frente a su propia dispersión.

**Observación 10.1** (los datos de este capítulo). Se usan las ciudades del curso (cap. 1): $20$ del Norte, $20$ del Centro y $20$ del Sur, con los 15 indicadores centrados y reducidos con pesos $1/n$ sobre las 60 ciudades, la tabla $Z$ del [cap. 1](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html). Casi todo el capítulo compara Norte contra Sur ($n=40$); las tres regiones aparecen en la sección 3. Como la regla que sale es invariante ante cambios de escala (sección 2), centrar y reducir con las 60 o con las 40 ciudades da las mismas clasificaciones.

*Diagrama: **El camino del discriminante.** Una tabla con grupos conocidos se descompone en dispersión de grupos y de dentro ($T=B+W$); los valores propios de $W^{-1}B$ dan los ejes; la regla asigna cada ciudad al grupo de mayor puntaje; el error se mide con las mismas ciudades (aparente) y dejando una fuera cada vez (validación cruzada). Con los 15 indicadores, Norte contra Sur: $\lambda_1=9{,}518$, error aparente $0{,}000$ y por validación cruzada $0{,}050$.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/10-discriminante.html#10-diagrama-1))

## El problema: ciudades del norte y del sur, ¿qué indicadores las separan?

> **Imagínalo así.** Un catador debe decir si un vino viene de la región A o de la B. Mirar solo el color confunde, porque hay vinos pálidos en las dos; probar solo la acidez también. Pero el catador experto combina varias señales, y a veces una señal que por sí sola no dice nada (el aroma de la madera) sirve para corregir otra (la acidez, que depende de la cosecha). Combinar bien es darle a cada señal el peso justo según cuánto se mezclan los dos grupos en ella y cuánto se parecen entre sí las señales.

La versión de las ciudades es literal. Norte contra Sur: ¿qué indicadores las distinguen? La primera respuesta es mirar uno a uno. Para cada indicador $j$, sobre las 40 ciudades, se calcula la **dispersión entre grupos** (*between-group scatter*) $B_{jj}=\sum_kn_k(\bar z_{kj}-\bar z_j)^2$ y la **dispersión de dentro** (*within-group scatter*) $W_{jj}=\sum_k\sum_{i\in k}(z_{ij}-\bar z_{kj})^2$ (sumas de cuadrados, sin dividir) y se compara el cociente $B_{jj}/W_{jj}$ (entre sobre dentro).

*Diagrama: **Cada indicador por separado.** Razón $B/W$ de los 15 indicadores para Norte contra Sur. Los tres del clima encabezan ($5{,}514$, $4{,}301$ y $4{,}078$); les siguen la mortalidad infantil ($0{,}836$) y la esperanza de vida ($0{,}568$); del empleo informal para abajo casi no hay separación.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/10-discriminante.html#10-diagrama-2))

Con dos grupos esa razón es la del $t$ de Student de dos muestras con varianza común: $t^2=(n-2)\,B_{jj}/W_{jj}$. Para la temperatura, $t=14{,}48$ y $38\cdot5{,}514=209{,}5=14{,}48^2$. El orden de la figura lo dicen los tres indicadores del clima; el resto, por sí solo, apenas distingue una región de la otra. Pero mirar uno a uno tiene dos límites. Primero, **los indicadores no son independientes**: temperatura, lluvia y sol tienen correlaciones de $-0{,}924$ (temperatura y lluvia), $0{,}926$ (temperatura y sol) y $-0{,}907$ (lluvia y sol), y los tres dicen casi lo mismo. Segundo, **un indicador inútil solo puede ser útil acompañado**: el ingreso tiene un cociente de $0{,}051$ y la mortalidad infantil de $0{,}836$; juntos, con el peso adecuado, llegan a $1{,}258$, más que cualquiera de los dos. La sección siguiente explica por qué: el ingreso sirve para *restar* de la mortalidad lo que ya explica el nivel de desarrollo, que dentro de cada región mueve a las dos a la vez.

El problema, entonces, queda planteado así: hay $n$ ciudades en $K$ grupos conocidos, cada una con un vector $z_i\in\mathbb R^p$; se busca una dirección $u$ tal que, al proyectar, los grupos queden **lejos entre sí relativo a su dispersión interna**. Es un problema de ajuste de la misma familia que el del [cap. 2](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html), con una diferencia esencial: el ACP maximiza la inercia proyectada total, que puede estar dominada por una variación que no tiene nada que ver con los grupos; el discriminante maximiza solo la parte que los separa.

## El discriminante lineal de Fisher: maximizar el cociente entre y dentro

Sea $g_k$ el centro del grupo $k$ (con $n_k$ ciudades), $g$ el centro de las $n$ ciudades. Las tres matrices de dispersión, de $p\times p$ y sin dividir, son

$$
T=\sum_{i=1}^n(z_i-g)(z_i-g)^\top,\qquad
W=\sum_{k=1}^K\sum_{i\in k}(z_i-g_k)(z_i-g_k)^\top,\qquad
B=\sum_{k=1}^Kn_k(g_k-g)(g_k-g)^\top .\tag{10.1}
$$

$T$ es la dispersión **total**, $W$ la de **dentro** (*within*) y $B$ la de **entre** grupos (*between*). Son las versiones matriciales de la inercia total, de dentro y de entre del [cap. 9](https://aaramirez.github.io/mate-multivariante/09-conglomerados.html), cuyas trazas son esas inercias. (En el cap. 11 la matriz de Gram del escalamiento también se llama $B$.)

**Lema 10.2** (Huygens matricial). $T=B+W$.

**Demostración · [Lema 10.2](https://aaramirez.github.io/mate-multivariante/10-discriminante.html#mv10-huygens).** Para $i$ en el grupo $k$, $z_i-g=(z_i-g_k)+(g_k-g)$. Al desarrollar el producto exterior aparecen $(z_i-g_k)(z_i-g_k)^\top$, $(g_k-g)(g_k-g)^\top$ y dos términos cruzados. Al sumar sobre $i\in k$ los cruzados valen $\bigl(\sum_{i\in k}(z_i-g_k)\bigr)(g_k-g)^\top$ y su transpuesta, y $\sum_{i\in k}(z_i-g_k)=0$ por definición de $g_k$. Quedan $W$ y $\sum_kn_k(g_k-g)(g_k-g)^\top=B$. $\blacksquare$

∎

Al proyectar sobre una recta con vector $u\ne0$, la dispersión total proyectada es $u^\top Tu$ y se parte igual: $u^\top Tu=u^\top Bu+u^\top Wu$. El **cociente de Fisher** (*Fisher's criterion*) es la parte de entre dividida entre la de dentro:

$$
J(u)=\frac{u^\top Bu}{u^\top Wu}.\tag{10.2}
$$

Solo importa la dirección de $u$, no su tamaño. Cuanto mayor $J$, mejor se ven separados los grupos en la recta.

*Diagrama: **Cuatro rectas para el mismo par de indicadores.** Ingreso y mortalidad infantil (en $Z$) de las 40 ciudades. Proyectadas sobre el eje del ingreso los grupos casi se mezclan ($J=0{,}051$); sobre el de la mortalidad se separan algo ($0{,}836$); sobre la recta que une los centros, mejor que el ingreso pero no mejor que la mortalidad ($0{,}679$); sobre la dirección de Fisher, mucho mejor ($1{,}258$).* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/10-discriminante.html#10-diagrama-3))

**Teorema 10.3** (Fisher). Sea $W$ definida positiva. El máximo de $J(u)$ sobre $u\ne0$ es el mayor valor propio $\lambda_1$ de $W^{-1}B$ y se alcanza en un vector propio $u_1$ correspondiente. Los vectores propios $u_2,u_3,\dots$ de los valores propios siguientes dan los máximos de $J$ entre las direcciones que cumplen $u^\top Wu_j=0$ para los $u_j$ anteriores. Todos los valores propios son reales y $\ge0$.

**Demostración · [Teorema 10.3](https://aaramirez.github.io/mate-multivariante/10-discriminante.html#mv10-fisher).** La idea es **blanquear** (*whitening*) la dispersión de dentro: cambiar de variable para que $W$ se vuelva la identidad y el problema sea el de un cociente de Rayleigh, que ya se resolvió en el [cap. 2](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html). $W$ es simétrica y definida positiva, tiene raíz cuadrada simétrica $W^{1/2}$ invertible. Con $v=W^{1/2}u$ (es decir, $u=W^{-1/2}v$),

$$
J(u)=\frac{v^\top\,(W^{-1/2}BW^{-1/2})\,v}{v^\top v}=\frac{v^\top Cv}{v^\top v},\qquad C=W^{-1/2}BW^{-1/2}.
$$

$C$ es simétrica y semidefinida positiva ($v^\top Cv=(W^{-1/2}v)^\top B(W^{-1/2}v)\ge0$ porque $B$ lo es). Por el teorema espectral, $C=\sum_k\lambda_ke_ke_k^\top$ con $e_k$ ortonormales y $\lambda_1\ge\lambda_2\ge\dots\ge0$; escribiendo $v=\sum_kc_ke_k$, $J=\sum_k\lambda_kc_k^2/\sum_kc_k^2\le\lambda_1$, con igualdad si y solo si $v$ está en el espacio propio de $\lambda_1$. Entre los $v$ ortogonales a $e_1,\dots,e_{j-1}$ el máximo es igual de directo: $\lambda_j$ en $e_j$. Volviendo a $u_k=W^{-1/2}e_k$: $W^{-1}Bu_k=W^{-1/2}\,C\,e_k=\lambda_ku_k$, así que los $\lambda_k$ son los valores propios de $W^{-1}B$ y los $u_k$ sus vectores propios, y $e_j\perp e_k$ es $u_j^\top Wu_k=0$. $\blacksquare$

∎

Geométricamente: tras multiplicar los datos por $W^{-1/2}$ la dispersión de dentro es una esfera, y en una esfera la mejor dirección es la que más separa los centros.

*Diagrama: **El cociente de Fisher contra el ángulo de la recta.** Para ingreso y mortalidad infantil, $J(\theta)$ vale $0{,}051$ sobre el eje del ingreso ($0^\circ$), sube hasta su máximo $1{,}258$ en $57{,}8^\circ$ (la dirección de Fisher, el mayor valor propio de $W^{-1}B$) y baja a $0{,}836$ sobre el eje de la mortalidad ($90^\circ$). La dirección que une los centros, a $103{,}1^\circ$, queda lejos del máximo.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/10-discriminante.html#10-diagrama-4))

> **Laboratorio interactivo: Gira una recta por dos nubes de colores y mira el cociente de Fisher llegar a su máximo**
>
> Escoges un par de indicadores (por omisión ingreso y mortalidad infantil) y giras una recta por las 40 ciudades. Debajo se ven las proyecciones de cada grupo y la curva de $J(\theta)$. Antes de revelar la dirección de Fisher apuestas si coincide con la que une los centros; al revelar se comparan las dos con el máximo. ¿Con qué pares coinciden casi exactamente, y con cuáles se separan más de $40^\circ$?
>
> Cada punto es una ciudad con los dos indicadores centrados y reducidos (el Z del curso). La recta pasa por el centro de las 40 ciudades. El cociente de Fisher J(θ) es la separación entre las dos medias proyectadas, al cuadrado, dividida entre la dispersión de dentro de los grupos proyectada: su máximo es el mayor valor propio de W⁻¹B, y se alcanza en la dirección W⁻¹(g₁ − g₂), que no es en general la que une los centros.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/10-discriminante.html#10-lab-1

Cuando hay solo dos grupos la solución tiene forma cerrada, y su demostración es corta.

**Teorema 10.4** (dos grupos). Si $K=2$, con $d=g_1-g_2$, entonces $B=\dfrac{n_1n_2}{n}\,dd^\top$ tiene rango 1, el único valor propio no nulo de $W^{-1}B$ es $\lambda_1=\dfrac{n_1n_2}{n}\,d^\top W^{-1}d$ y el vector propio es proporcional a $W^{-1}d$.

**Demostración · [Teorema 10.4](https://aaramirez.github.io/mate-multivariante/10-discriminante.html#mv10-dos).** Como $ng=n_1g_1+n_2g_2$, $g_1-g=\frac{n_2}{n}d$ y $g_2-g=-\frac{n_1}{n}d$. Entonces

$$
B=n_1\frac{n_2^2}{n^2}dd^\top+n_2\frac{n_1^2}{n^2}dd^\top=\frac{n_1n_2(n_2+n_1)}{n^2}dd^\top=\frac{n_1n_2}{n}dd^\top .
$$

Para cualquier $u$, $W^{-1}Bu=\frac{n_1n_2}{n}(d^\top u)\,W^{-1}d$: la imagen está siempre en la recta generada por $W^{-1}d$, de modo que un vector propio con valor propio no nulo es múltiplo de $W^{-1}d$. Al aplicarlo a $u=W^{-1}d$ se obtiene $\frac{n_1n_2}{n}(d^\top W^{-1}d)\,W^{-1}d$: el valor propio es el escrito. $\blacksquare$

∎

La dirección $W^{-1}d$ no es la de $d$. Si los indicadores casi no tuvieran correlación dentro de los grupos y tuvieran varianzas parecidas ($W$ casi un múltiplo de la identidad), las dos coincidirían: es el caso de la temperatura con el ingreso, que tienen correlación de dentro $0{,}129$ y direcciones a $1{,}7^\circ$. Con ingreso y mortalidad infantil la correlación de dentro es $-0{,}732$ y las direcciones difieren $45{,}3^\circ$. La multiplicación por $W^{-1}$ **descuenta** lo que ya se mueve junto dentro de cada grupo: eso explica que el ingreso entre con *peso positivo* en la dirección de Fisher ($0{,}534$, contra $0{,}846$ de la mortalidad, con la dirección orientada hacia el Norte) aunque el Norte tenga, en promedio, menos ingreso que el Sur.

*Diagrama: **Blanquear la dispersión de dentro.** Izquierda: el mismo par, con elipses de $1$ y $2$ desviaciones de la covarianza de dentro $W/(n-2)$, inclinadas porque ingreso y mortalidad se mueven juntos. Derecha: tras multiplicar por $W^{-1/2}$, las elipses son círculos, y la mejor recta es la que une los centros.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/10-discriminante.html#10-diagrama-5))

**Observación 10.5** (la regla no depende de las unidades). Si se cambian los indicadores por $z'=Az+b$ con $A$ invertible (cambiar de unidad, estandarizar, mezclar indicadores), entonces $B'=ABA^\top$ y $W'=AWA^\top$ y $W'^{-1}B'=A^{-\top}(W^{-1}B)A^\top$, que es semejante a $W^{-1}B$: **los valores propios no cambian**, y los ejes se transforman con $u'=A^{-\top}u$ de modo que la proyección $u^\top z$ es la misma. Es la invarianza afín del [cap. 3](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html), la misma que tiene la distancia de Mahalanobis. El contraste con el ACP es completo: sus ejes cambian con la unidad. Por eso al discriminante se le puede dar $X$ o $Z$ y da lo mismo.

Con los 15 indicadores y Norte contra Sur el valor propio es $\lambda_1=9{,}518$. Una forma de leerlo: $\lambda_1/(1+\lambda_1)=0{,}905$ es la fracción de la dispersión total proyectada que es de entre grupos sobre la mejor recta, el $R^2$ de un análisis de varianza de la proyección; es el cuadrado de la correlación canónica entre los indicadores y la variable «grupo», y el [cap. 11](https://aaramirez.github.io/mate-multivariante/11-correlacion-canonica-y-escalamiento.html) vuelve sobre ese parentesco.

## Valores propios de W⁻¹B y ejes canónicos

Con $K$ grupos hay más de una dirección útil, los **ejes canónicos** (*canonical variates*). Los valores propios de $W^{-1}B$ los ordenan por su poder separador.

**Proposición 10.6** (los ejes canónicos). (a) $W^{-1}B$ tiene a lo más $r=\min(p,K-1)$ valores propios positivos; los demás son cero. (b) Las variables canónicas $s_k=u_k^\top(z-g)$ no tienen correlación dentro de los grupos: $u_j^\top Wu_k=0$ si $j\ne k$; con $u_k^\top Wu_k=n-K$ tienen varianza de dentro 1. (c) $\prod_k(1+\lambda_k)=\det T/\det W$.

**Demostración · [Proposición 10.6](https://aaramirez.github.io/mate-multivariante/10-discriminante.html#mv10-ejes).** (a) La suma $\sum_kn_k(g_k-g)=0$ (porque $\sum_kn_kg_k=ng$) dice que los $K$ vectores $g_k-g$ son linealmente dependientes: generan un subespacio de dimensión a lo más $K-1$. $B=\sum_kn_k(g_k-g)(g_k-g)^\top$ tiene su imagen en ese subespacio, así que $\operatorname{rango}B\le K-1$; también $\le p$. Los valores propios positivos de $W^{-1}B$ son los de $C=W^{-1/2}BW^{-1/2}$, que tiene el mismo rango que $B$. (b) Es la ortogonalidad $e_j^\top e_k=0$ de la demostración de Fisher, escrita en $u$; la normalización $u_k^\top Wu_k=n-K$ se elige para que la covarianza de dentro estimada, $W/(n-K)$, sea 1. (c) $T=B+W=W^{1/2}(I+C)W^{1/2}$, de donde $\det T=\det W\cdot\det(I+C)=\det W\prod_k(1+\lambda_k)$. $\blacksquare$

∎

Con las tres regiones ($K=3$, $n=60$, $p=15$) hay dos valores propios positivos, $\lambda_1=5{,}660$ y $\lambda_2=0{,}584$, así que los dos ejes explican $90{,}65\,\%$ y $9{,}35\,\%$ de la separación (la parte de cada uno en la suma $\lambda_1+\lambda_2$). El eje 1 opone el Norte al Sur. Se lee mejor por las correlaciones de cada indicador con el eje que por sus coeficientes: temperatura $-0{,}965$, lluvia $0{,}953$ y sol $-0{,}941$ (el signo de un eje es arbitrario), el clima de siempre. El eje 2, que separa al **Centro** de los extremos, se lee con el ingreso ($-0{,}677$), el desempleo ($0{,}673$) y la mortalidad infantil ($0{,}587$): el desarrollo. Los coeficientes $u_k$ de variables muy correlacionadas (temperatura, lluvia, sol) se compensan entre sí y pueden ser grandes con signos opuestos, igual que en la regresión múltiple: no se leen uno a uno.

*Diagrama: **El plano canónico de las tres regiones.** Las 60 ciudades con los dos ejes de $W^{-1}B$, cuyas coordenadas se escalan para que la dispersión de dentro valga 1 en cada eje. Las zonas son la regla de «centro más cercano»; las cuatro ciudades con círculo oscuro (Puerto Alba, Río Seco, Fiordo y Sauces) caen en la zona del Centro: error aparente $4/60=0{,}067$. A la derecha, la parte de cada eje y la lambda de Wilks $\Lambda=0{,}0948$.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/10-discriminante.html#10-diagrama-6))

> **Laboratorio interactivo: Tres regiones: mira los dos ejes canónicos de W⁻¹B y cómo separan las tres nubes en el plano**
>
> Escoges qué indicadores usar (los 15, el clima, todo menos el clima…) y el plano: el canónico o el del ACP del [cap. 4](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html). En el canónico se pintan las zonas de la regla. Antes de revelar apuestas cuál de los dos planos separa mejor las tres regiones; al comparar, la razón entre/dentro de cada eje lo decide. ¿Qué pasa con los dos planos cuando solo se usa el clima?
>
> Toca o pasa el ratón sobre una ciudad para ver su nombre. En el plano canónico las coordenadas están escaladas para que la varianza de dentro de cada grupo sea 1 en cada eje: la distancia euclídea del plano es la de Mahalanobis, y la regla con probabilidades iguales asigna cada punto al centro más cercano. Las zonas pintadas son esa regla vista en el plano.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/10-discriminante.html#10-lab-4

La proposición siguiente justifica pasar del espacio de 15 dimensiones al plano.

**Proposición 10.7** (clasificar en el plano canónico). Con probabilidades a priori iguales, asignar $z$ al grupo de centro más cercano en la distancia de Mahalanobis de $W$ da el mismo resultado que asignarlo al centro más cercano en el espacio de las $r$ variables canónicas con la distancia euclídea.

**Demostración · [Proposición 10.7](https://aaramirez.github.io/mate-multivariante/10-discriminante.html#mv10-reduccion).** En las coordenadas blanqueadas $\tilde z=W^{-1/2}z$ la distancia de Mahalanobis es la euclídea. Los vectores $\tilde g_k-\tilde g$ generan el subespacio $H$ de dimensión $r$ donde viven las diferencias entre centros, y los vectores propios $e_1,\dots,e_r$ de $C$ con valor propio positivo son una base ortonormal de $H$ (porque $C$ es la dispersión entre grupos de los datos blanqueados). Descompón $\tilde z-\tilde g=h+h^\perp$ con $h\in H$ y $h^\perp\perp H$. Para cada grupo, $\|\tilde z-\tilde g_k\|^2=\|h-(\tilde g_k-\tilde g)\|^2+\|h^\perp\|^2$ porque $\tilde g_k-\tilde g\in H$; el segundo sumando es el mismo para todos los grupos. Comparar las distancias a los centros es comparar el primer sumando, que usa solo las coordenadas $e_j^\top(\tilde z-\tilde g)$, $j\le r$: las variables canónicas. $\blacksquare$

∎

Por eso las zonas pintadas son la regla exacta de los 15 indicadores, no una aproximación: con tres grupos los dos ejes agotan toda la información. Con más grupos, o si se prescinde de los ejes con $\lambda$ pequeño, se pierde algo: es el discriminante de rango reducido, que da un plano de dibujo y a veces una regla más estable.

## Regla de clasificación y su relación con la normal con covarianzas iguales

Hasta aquí Fisher no supuso nada sobre la forma de los datos: solo medias y varianzas. La regla de clasificación aparece al preguntar qué grupo es más probable para una ciudad nueva, y ahí sí entra una distribución.

**Teorema 10.8** (la regla lineal). Sean dos grupos con densidades normales $N(\mu_1,\Sigma)$ y $N(\mu_2,\Sigma)$, con la misma covarianza $\Sigma$ definida positiva, y probabilidades a priori $\pi_1,\pi_2$. La regla que minimiza la probabilidad de error asigna $x$ al grupo $k$ de mayor

$$
\delta_k(x)=x^\top\Sigma^{-1}\mu_k-\tfrac12\mu_k^\top\Sigma^{-1}\mu_k+\ln\pi_k ,\tag{10.3}
$$

es decir, al grupo 1 si y solo si $(\mu_1-\mu_2)^\top\Sigma^{-1}\bigl(x-\tfrac{\mu_1+\mu_2}2\bigr)>\ln(\pi_2/\pi_1)$. Es una **regla lineal** en $x$.

**Demostración · [Teorema 10.8](https://aaramirez.github.io/mate-multivariante/10-discriminante.html#mv10-regla).** La probabilidad a posteriori de $k$ es proporcional a $\pi_kf_k(x)$, y la regla de Bayes escoge el $k$ que la maximiza. Tomando logaritmo, $\ln\pi_kf_k(x)=\ln\pi_k-\tfrac p2\ln2\pi-\tfrac12\ln\det\Sigma-\tfrac12(x-\mu_k)^\top\Sigma^{-1}(x-\mu_k)$, y los términos que no dependen de $k$ no cuentan. Al desarrollar el cuadrado, $-\tfrac12x^\top\Sigma^{-1}x$ tampoco depende de $k$ (porque $\Sigma$ es **la misma**), y queda $\delta_k(x)$ salvo constantes. La diferencia es $\delta_1-\delta_2=(\mu_1-\mu_2)^\top\Sigma^{-1}x-\tfrac12(\mu_1^\top\Sigma^{-1}\mu_1-\mu_2^\top\Sigma^{-1}\mu_2)+\ln\frac{\pi_1}{\pi_2}$ y, como $\mu_1^\top\Sigma^{-1}\mu_1-\mu_2^\top\Sigma^{-1}\mu_2=(\mu_1-\mu_2)^\top\Sigma^{-1}(\mu_1+\mu_2)$, es positiva si y solo si se cumple la desigualdad enunciada. $\blacksquare$

∎

La conexión con Fisher es inmediata: al estimar con la muestra ($\mu_k$ por $g_k$, $\Sigma$ por $W/(n-K)$) el vector $\Sigma^{-1}(\mu_1-\mu_2)$ es proporcional a $W^{-1}(g_1-g_2)$, **la misma dirección** del teorema de los dos grupos. Fisher llegó sin suponer normalidad, solo pidiendo separación; la regla de Bayes llega con la hipótesis de normalidad con covarianza común. Con probabilidades iguales la regla es, además, **el centro más cercano en la distancia de Mahalanobis** del [cap. 1](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html) (ejercicio 6). La frontera pasa por el punto medio pero **no es la mediatriz** del segmento: la inclina $\Sigma^{-1}$.

*Diagrama: **La regla de dos normales con la misma covarianza.** Izquierda: en una dimensión las dos densidades se cruzan en el punto medio, y las colas más allá de la frontera son los errores. Derecha: en el plano, las elipses de igual forma y la frontera, una recta por el punto medio inclinada por $\Sigma^{-1}$.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/10-discriminante.html#10-diagrama-7))

**Proposición 10.9** (el error de la regla lineal). Con probabilidades iguales y $\Delta^2=(\mu_1-\mu_2)^\top\Sigma^{-1}(\mu_1-\mu_2)$ (el cuadrado de la distancia de Mahalanobis entre los centros), la probabilidad de error de la regla de Bayes es $\Phi(-\Delta/2)$, con $\Phi$ la función de distribución de la normal estándar.

**Demostración · [Proposición 10.9](https://aaramirez.github.io/mate-multivariante/10-discriminante.html#mv10-error).** Sea $s(x)=(\mu_1-\mu_2)^\top\Sigma^{-1}(x-\tfrac{\mu_1+\mu_2}2)$, que es lineal en $x$. Si $x\sim N(\mu_1,\Sigma)$, $s$ es normal con media $(\mu_1-\mu_2)^\top\Sigma^{-1}\tfrac{\mu_1-\mu_2}2=\Delta^2/2$ y varianza $(\mu_1-\mu_2)^\top\Sigma^{-1}\Sigma\Sigma^{-1}(\mu_1-\mu_2)=\Delta^2$. Se clasifica mal al grupo 1 cuando $s<0$: $P=\Phi\bigl(\frac{0-\Delta^2/2}{\Delta}\bigr)=\Phi(-\Delta/2)$. Por simetría el error del grupo 2 es el mismo. $\blacksquare$

∎

Con $\Delta=2{,}4$ (la figura) el error es $\Phi(-1{,}2)=0{,}115$. Con los datos de las ciudades, la distancia de Mahalanobis estimada entre el centro del Norte y el del Sur, con los 15 indicadores y $W/(n-2)$, es $D=6{,}014$ y $\Phi(-D/2)=0{,}0013$. Ese $0{,}13\,\%$ es tan optimista como el error aparente: sale de $D$ estimada con las mismas 40 ciudades, y con $n=40$ y $p=15$ está inflada. La sección 6 mide el error de forma honesta.

**Probabilidades a priori.** Si el Sur fuera cuatro veces menos frecuente que el Norte, $\ln(\pi_2/\pi_1)$ ya no es cero y la frontera se corre hacia el grupo menos probable; es la regla del ejercicio 5. Por omisión las implementaciones (scikit-learn y el paquete **MASS** de R, *Modern Applied Statistics with S*) toman $\pi_k=n_k/n$.

**Una advertencia sobre las ciudades del Centro.** Con la regla Norte contra Sur, las 20 ciudades del Centro se reparten $14$ al Norte y $6$ al Sur: la regla asigna **siempre** a uno de los dos grupos, aunque la ciudad no se parezca a ninguno. La Capital cae en el Sur (puntajes $-8{,}0$ contra $-5{,}3$), pero su distancia de Mahalanobis al cuadrado es $148{,}8$ al centro del Norte y $143{,}4$ al del Sur, contra $10{,}6$ y $72{,}8$ de Dunas, que sí es del Norte: está lejos de las dos nubes. Una regla de clasificación debe acompañarse con una medida de lejanía: sin ella, un dato atípico recibe etiqueta con la misma seguridad que uno típico.

**Cuando las covarianzas difieren.** Si cada grupo tiene su $\Sigma_k$, el término $x^\top\Sigma_k^{-1}x$ ya no se cancela y la regla es **cuadrática** (*quadratic discriminant analysis*): $\delta_k(x)=-\tfrac12\ln\det\Sigma_k-\tfrac12(x-\mu_k)^\top\Sigma_k^{-1}(x-\mu_k)+\ln\pi_k$, con fronteras que son cónicas. Cuesta más parámetros ($\tfrac12p(p+1)$ por grupo) y se estima peor con pocos datos. La regla lineal sigue siendo muy buena mientras las covarianzas no sean muy distintas.

*Diagrama: **Recta o curva.** Izquierda: dos nubes con la misma covarianza (identidad) y centros a distancia 3; la frontera óptima es una recta. Derecha: la nube del grupo 2 cuatro veces más dispersa; la frontera óptima rodea al grupo 1 y la recta de la regla lineal pierde a muchos puntos del grupo 2.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/10-discriminante.html#10-diagrama-8))

> **Laboratorio interactivo: Mueve las covarianzas de los grupos y mira cuándo la frontera lineal deja de ser buena**
>
> Dos nubes sintéticas, que no son las ciudades, con 100 puntos por grupo y semilla 2026: el grupo A con covarianza identidad y el B con la dispersión, el alargamiento y el giro que escojas. Se dibujan la frontera lineal (con covarianza común) y la cuadrática, y se miden los errores en 3 000 puntos nuevos por grupo. Antes de revelar apuestas qué pasa con la frontera lineal cuando el B es cuatro veces más disperso. ¿Con qué alargamiento y giro del B se estropea la lineal aunque la dispersión total sea la misma?
>
> Las nubes no son las ciudades: se construyen aparte con 100 puntos por grupo y semilla 2026. El grupo A tiene covarianza identidad y centro en (−d/2, 0); el B tiene centro en (d/2, 0) y covarianza s por una elipse de cociente de ejes e girada. Las dos fronteras se ajustan con la muestra; los errores se miden en 3 000 puntos nuevos por grupo. El error óptimo usa las covarianzas verdaderas.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/10-discriminante.html#10-lab-2

## Comparar grupos: la T² de Hotelling y el MANOVA en este contexto (desarrollados en Modelos lineales)

Separar bien no es lo mismo que **probar** que los grupos difieren. Lo segundo es un contraste de hipótesis y su desarrollo completo, con la distribución exacta bajo normalidad, está en [Modelos lineales (cap. 14, el modelo lineal multivariante)](https://aaramirez.github.io/mate-modelos-lineales/14-modelo-lineal-multivariante.html). Aquí solo se ve cómo se lee con las matrices de este capítulo.

Con dos grupos, la $T^2$ de **Hotelling** (*Hotelling's* $T^2$) es $T^2=\dfrac{n_1n_2}{n}\,d^\top S_p^{-1}d$ con $S_p=W/(n-2)$, la covarianza de dentro con $n-2$ en el denominador (la insesgada: aquí sí importa el $n-1$ y no el $n$). Comparándola con el teorema de los dos grupos:

$$
T^2=(n-2)\,\frac{n_1n_2}{n}\,d^\top W^{-1}d=(n-2)\,\lambda_1 .\tag{10.4}
$$

La $T^2$ **es** el valor propio de Fisher multiplicado por $n-2$: lo que Fisher maximizó es el estadístico del contraste. Para Norte contra Sur con los 15 indicadores, $T^2=38\cdot9{,}518=361{,}7$ y $F=\dfrac{n-p-1}{p(n-2)}T^2=15{,}23$ con $15$ y $24$ grados de libertad, valor $p\approx9\times10^{-9}$.

Con $K$ grupos se contrasta que los $K$ centros son iguales con el **MANOVA** (*multivariate analysis of variance*), que compara $B$ con $W$. La **lambda de Wilks** (*Wilks' lambda*) $\Lambda=\det W/\det T$ resume la comparación en un número, y el inciso (c) de la proposición de la sección 3 da su fórmula:

$$
\Lambda=\frac{\det W}{\det T}=\prod_{k}\frac1{1+\lambda_k}.\tag{10.5}
$$

Cerca de 1, los grupos no se distinguen; cerca de 0, se distinguen mucho. Con tres regiones, $\Lambda=\frac1{6{,}660}\cdot\frac1{1{,}584}=0{,}0948$. Los otros tres criterios del MANOVA (Pillai, Hotelling-Lawley y Roy) son también funciones de los mismos $\lambda_k$: $\sum\lambda_k/(1+\lambda_k)$, $\sum\lambda_k$ y $\lambda_1$ (con alguna transformación).

Dos cosas no se deben confundir. **Significativo no es clasificable**: con $p\approx9\times10^{-9}$ la hipótesis de centros iguales no se sostiene, y aun así la validación cruzada se equivoca en $5\,\%$ de las ciudades. Y los contrastes suponen **normalidad y covarianza común**, las mismas hipótesis de la regla lineal.

## Tasas de error aparente y por validación cruzada

El **error aparente** (*apparent error*, o de resustitución) clasifica con la regla ajustada las mismas ciudades con las que se ajustó. Es la medida natural y la más engañosa: la regla ha visto cada ciudad y se ha acomodado a ella. Con los 15 indicadores, las 40 ciudades se clasifican sin fallo. La **validación cruzada dejando uno fuera** (*leave-one-out cross-validation*) quita la ciudad $i$, ajusta la regla con las otras 39, clasifica la $i$ y repite para $i=1,\dots,40$; el error es la proporción de fallos.

*Diagrama: **Dejando uno fuera.** Cada ciudad es, a su turno, la que se quita: se ajusta con las 39 restantes (centros, $W$ y probabilidades a priori de nuevo), se clasifica y se anota si acertó. Con los 15 indicadores fallan El Helecho y Sauces (del Sur, clasificadas como Norte): $2/40=0{,}050$.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/10-discriminante.html#10-diagrama-9))

Los números cuentan la historia completa:

| indicadores | aparente | validación cruzada |
|---|---|---|
| los 15 | $0{,}000$ | $0{,}050$ |
| solo clima (3) | $0{,}000$ | $0{,}000$ |
| sin el clima (12) | $0{,}025$ | $0{,}150$ |
| sin el clima ni la mortalidad (11) | $0{,}125$ | $0{,}175$ |
| ingreso y mortalidad | $0{,}050$ | $0{,}150$ |
| mortalidad y esperanza | $0{,}150$ | $0{,}200$ |
| ingreso y empleo informal | $0{,}200$ | $0{,}250$ |

Tres lecturas. Primera, **la validación cruzada suele ser mayor que el aparente** (en esta tabla lo es siempre, o igual): el aparente es optimista porque ajusta y evalúa con los mismos datos. Segunda, **el solo clima basta**: tres indicadores logran $0$ y $0$, y agregar los otros doce no mejora la clasificación; solo agrega parámetros ($15$ coeficientes y $120$ en la covarianza, con $40$ ciudades) y la validación cruzada sube a $0{,}050$. Tercera, **quitar el clima no deja a la mortalidad infantil sola**: la mortalidad es casi un indicador del clima en esta tabla (su correlación con la temperatura es $0{,}530$), y sin ella, con los 11 restantes, el error sube a $0{,}125$ y $0{,}175$.

*Diagrama: **Aparente y validación cruzada al agregar columnas.** Izquierda: agregando los indicadores de menos a más separador, el aparente baja de $0{,}45$ a $0$ y el de validación cruzada de $1{,}00$ a $0{,}05$, siempre por encima. Derecha: los 15 indicadores más $k$ columnas de ruido normal con semilla 2026; el aparente se queda en $0{,}000$ y el de validación cruzada sube a $0{,}275$ con 20 columnas.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/10-discriminante.html#10-diagrama-10))

La figura de la derecha es la lección del capítulo. Cada columna de ruido no tiene nada que ver con la región, pero la regla puede usarla para acomodarse mejor a las 40 ciudades: el error aparente nunca baja de $0{,}000$, así que no avisa. La validación cruzada sí: sube de $0{,}050$ a $0{,}275$. Y con **solo ruido** (20 columnas normales, ninguna relacionada con la región) el error aparente es $0{,}175$ y el de validación cruzada $0{,}500$: azar puro, que el aparente disfraza de acierto en más de cuatro de cada cinco ciudades.

**Una trampa que sí es sutil.** Si los indicadores se eligieron mirando las 40 ciudades, la validación cruzada de ese subconjunto ya no es honesta: la información de la ciudad que se deja fuera ya entró en la selección. La regla correcta es repetir **todo** el procedimiento (la selección incluida) dentro de cada pliegue. Dejar uno fuera es solo una de varias: con $K$ pliegues (5 o 10) el ajuste se repite menos veces y suele tener menos varianza; con una partición fija se pierden datos que, con 40 ciudades, no sobran.

> **Laboratorio interactivo: Error aparente contra validación cruzada: quita una ciudad, reajusta y clasifícala; agrega indicadores y mira cómo se separan las dos tasas de error**
>
> Marcas indicadores y agregas, si quieres, columnas de ruido. El error aparente se ve de inmediato; antes de comprobar la validación cruzada apuestas qué valdrá con los 15. Luego puedes escoger una ciudad, quitarla del ajuste y ver cómo cambia su puntaje. La segunda gráfica pone, ciudad por ciudad, el puntaje con y sin ella en el ajuste. ¿Cuántas columnas de ruido hacen falta para que la validación cruzada pase del $15\,\%$?
>
> Las 40 ciudades del Norte y del Sur con los indicadores que marques (más columnas de ruido normal con semilla 2026, que no tienen relación con la región). El puntaje es δ(Norte) − δ(Sur) de la regla lineal: positivo clasifica como Norte. Con la ciudad fuera del ajuste, el puntaje se mueve hacia el lado equivocado, y por eso la validación cruzada es mayor. El orden de la curva se decidió mirando las 40 ciudades: una selección honesta tendría que repetirse dentro de cada pliegue.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/10-discriminante.html#10-lab-3

### Práctica (en la terminal): Ajusta `LinearDiscriminantAnalysis` en Python y `MASS::lda` en R sobre las ciudades del Norte y del Sur y compara el error aparente con el de validación cruzada

Vas a ajustar el discriminante de Norte contra Sur con los 15 indicadores, sin el clima y con dos indicadores, agregar columnas de ruido y ver cómo el error aparente no avisa; y a dibujar el plano canónico de las tres regiones. Trabaja en la carpeta `multivariante` del [cap. 1](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html), con el entorno activado (para quien llegue directo, también se descarga `ciudades.py` y `ciudades.csv`):

```
# Windows
cd $HOME\multivariante
.venv\Scripts\activate
curl.exe -O https://aaramirez.github.io/mate-multivariante/datos/ciudades.py
curl.exe -O https://aaramirez.github.io/mate-multivariante/datos/ciudades.csv

# macOS y Linux
cd ~/multivariante
source .venv/bin/activate
curl -O https://aaramirez.github.io/mate-multivariante/datos/ciudades.py
curl -O https://aaramirez.github.io/mate-multivariante/datos/ciudades.csv
```

1. En Python. Guarda este programa como `discriminante.py` y córrelo.

```
"""Discriminante: Norte contra Sur con el discriminante lineal, error aparente y por validación cruzada, y las tres regiones (cap. 10).
Uso: python discriminante.py   (en la carpeta multivariante, con el entorno activado; escribe discriminante.png)"""
import matplotlib.pyplot as plt
import numpy as np
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis as LDA
from sklearn.model_selection import LeaveOneOut, cross_val_score

from ciudades import ciudades, indicadores

df = ciudades()
I = indicadores()
Z = ((df[I] - df[I].mean()) / df[I].std(ddof=0)).to_numpy()      # centradas y reducidas, pesos 1/n
region = df.region.to_numpy()

def errores(Zs, y):
    """Error aparente (la regla sobre las mismas ciudades) y por validación cruzada dejando uno fuera."""
    aparente = 1 - LDA().fit(Zs, y).score(Zs, y)
    cruzada = 1 - cross_val_score(LDA(), Zs, y, cv=LeaveOneOut()).mean()
    return aparente, cruzada

# 1. Norte contra Sur (40 ciudades)
m = np.isin(region, ["Norte", "Sur"])
Zs, y = Z[m], region[m]
sin_clima = [j for j, v in enumerate(I) if v not in ("temperatura", "lluvia", "sol")]
for nombre, cols in [("los 15 indicadores", list(range(15))), ("sin el clima (12)", sin_clima),
                     ("ingreso y mortalidad", [I.index("ingreso"), I.index("mortalidad")])]:
    a, c = errores(Zs[:, cols], y)
    print(f"{nombre:24s} error aparente {a:.3f}   validación cruzada {c:.3f}")

# 2. los 15 indicadores más columnas de ruido (la validación cruzada avisa, el error aparente no)
rng = np.random.default_rng(2026)
ruido = rng.standard_normal((40, 20))
for k in (0, 5, 10, 15, 20):
    a, c = errores(np.column_stack([Zs, ruido[:, :k]]), y)
    print(f"15 indicadores + {k:2d} de ruido: aparente {a:.3f}   validación cruzada {c:.3f}")

# 3. tres regiones: los dos ejes canónicos
lda3 = LDA().fit(Z, region)
print("ejes canónicos, parte de la separación:", np.round(lda3.explained_variance_ratio_, 4))
print(f"tres regiones: error aparente {1 - lda3.score(Z, region):.3f}")
F = lda3.transform(Z)
colores = {"Norte": "tab:red", "Centro": "tab:blue", "Sur": "tab:green"}
plt.figure(figsize=(7, 5))
for r, c in colores.items():
    k = region == r
    plt.scatter(F[k, 0], F[k, 1], c=c, label=r, s=25)
plt.xlabel(f"Eje 1 ({100 * lda3.explained_variance_ratio_[0]:.1f} %)")
plt.ylabel(f"Eje 2 ({100 * lda3.explained_variance_ratio_[1]:.1f} %)")
plt.legend()
plt.tight_layout()
plt.savefig("discriminante.png", dpi=120)
plt.show()
```

```
python discriminante.py
```

2. En R, con `MASS`. El guion lee los datos de la web y corre en R instalado (`install.packages("MASS")` una sola vez, aunque suele venir con R) o en [webR](https://webr.r-wasm.org/latest/), el R del navegador (`MASS` está disponible allí). Guárdalo como `discriminante.R`.

```
# Discriminante con MASS::lda: Norte contra Sur y las tres regiones (cap. 10 de Análisis multivariante)
library(MASS)
d <- read.csv("https://aaramirez.github.io/mate-multivariante/datos/ciudades.csv")
ind <- names(d)[6:20]                                  # los 15 indicadores
ns <- d[d$region != "Centro", ]
y <- factor(ns$region)
errores <- function(cols) {
  Z <- scale(ns[, cols, drop = FALSE])
  ap <- mean(predict(lda(Z, grouping = y))$class != y)
  cv <- mean(lda(Z, grouping = y, CV = TRUE)$class != y)   # dejando uno fuera
  c(aparente = ap, validacion_cruzada = cv)
}
clima <- c("temperatura", "lluvia", "sol")
print(round(rbind(todos = errores(ind), sin_clima = errores(setdiff(ind, clima)),
                  ingreso_mortalidad = errores(c("ingreso", "mortalidad"))), 3))
Z3 <- scale(d[, ind])
l3 <- lda(Z3, grouping = factor(d$region))
print(round(l3$svd^2 / sum(l3$svd^2), 4))             # parte de la separación de cada eje canónico
print(table(real = d$region, clasificada = predict(l3)$class))
```

```
Rscript discriminante.R
```

**Qué observar:** en Python, con los 15 indicadores el error aparente es $0{,}000$ y el de validación cruzada $0{,}050$; sin el clima, $0{,}025$ y $0{,}150$; con ingreso y mortalidad, $0{,}050$ y $0{,}150$. Con $k$ columnas de ruido el aparente sigue en $0{,}000$ mientras la validación cruzada pasa de $0{,}050$ ($k\le10$) a $0{,}175$ ($k=15$) y $0{,}275$ ($k=20$). Los dos ejes canónicos explican $0{,}9065$ y $0{,}0935$ y el error aparente de las tres regiones es $0{,}067$ (`discriminante.png` es el plano canónico de la sección 3, con el signo de los ejes que escoja el algoritmo). En R el aparente y los ejes coinciden; la validación cruzada de `MASS` da $0{,}050$, $0{,}100$ y $0{,}125$, un poco menos que scikit-learn en los dos últimos, porque `lda(CV = TRUE)` conserva las probabilidades a priori de todo el conjunto en cada pliegue y scikit-learn las recalcula. La tabla de confusión de las tres regiones tiene $4$ ciudades fuera de la diagonal ($2$ del Norte y $2$ del Sur, todas clasificadas como Centro).

> **En la práctica.** **Dónde vive el discriminante.** `LinearDiscriminantAnalysis` en scikit-learn y `lda` en el paquete `MASS` de R son el mismo método; el segundo se usa mucho en ecología y en biología para clasificar especies por medidas del cuerpo, como en el estudio de los lirios de Fisher. En reconocimiento de patrones, las «fisherfaces» proyectan imágenes de rostros sobre los ejes de $W^{-1}B$. En finanzas, el *Z-score* de Altman para predecir quiebras es un discriminante lineal de cinco indicadores contables. Cuando no se cree en la normalidad se prefiere la regresión logística (el modelo lineal generalizado de [Modelos lineales](https://aaramirez.github.io/mate-modelos-lineales/11-regresion-logistica-y-glm.html)), que modela directamente la probabilidad de cada grupo; el discriminante gana cuando hay pocos datos y los grupos son aproximadamente normales con covarianza común.

## Ejercicios

**Ejercicio 10.1** ★☆☆. Con las 40 ciudades de Norte y Sur la razón entre dispersión de grupos y de dentro de la temperatura es $B/W=5{,}514$. Calcula el estadístico $t$ de Student de dos muestras con varianza común y el valor de $t^2$.

**Pista.** Con dos grupos, $t^2=(n-2)\,B/W$.

**Solución.** $t^2=38\cdot5{,}514=209{,}5$ y $|t|=14{,}48$, que coincide con el $t$ de dos muestras de la temperatura entre las 20 ciudades del Norte y las 20 del Sur.

**Ejercicio 10.2** ★☆☆. En $\mathbb R$ hay dos grupos, $\{1,2,3\}$ y $\{5,6,7\}$. Calcula $T$, $W$ y $B$, comprueba $T=B+W$ y calcula $J$.

**Pista.** El centro total es $4$ y los de los grupos son $2$ y $6$.

**Solución.** $T=9+4+1+1+4+9=28$. $W=(1+0+1)+(1+0+1)=4$. $B=3(2-4)^2+3(6-4)^2=24$. $B+W=28=T$. $J=B/W=6$.

**Ejercicio 10.3** ★★☆. Dos grupos de $5$ puntos en el plano tienen centros $g_1=(2,1)$ y $g_2=(0,0)$ y matriz de dentro $W=\begin{pmatrix}8&4\\4&6\end{pmatrix}$. Calcula la dirección de Fisher y $\lambda_1$, y compara $J$ en esa dirección con $J$ en la dirección $d=g_1-g_2$.

**Pista.** $W^{-1}=\frac1{32}\begin{pmatrix}6&-4\\-4&8\end{pmatrix}$ y $\lambda_1=\frac{n_1n_2}{n}d^\top W^{-1}d$.

**Solución.** $u=W^{-1}d=\frac1{32}(12-4,\,-8+8)=(0{,}25,\,0)$: la dirección de Fisher es el eje horizontal, aunque los centros no están en él. Con $n_1n_2/n=2{,}5$: $\lambda_1=2{,}5\,(d^\top u)=2{,}5\cdot0{,}5=1{,}25$. En la dirección de $d$: $d^\top Bd=2{,}5(d^\top d)^2=62{,}5$ y $d^\top Wd=8\cdot4+2\cdot4\cdot2+6=54$, de donde $J=1{,}157<1{,}25$.

**Ejercicio 10.4** ★★☆. Demuestra que los valores propios de $W^{-1}B$ no cambian si los datos se transforman con $z'=Az+b$, con $A$ invertible, y escribe cómo cambian los ejes.

**Pista.** Calcula cómo cambian $B$ y $W$: los centros se transforman igual que los puntos.

**Solución.** Los centros cumplen $g_k'=Ag_k+b$ y $g'=Ag+b$, y $z_i'-g_k'=A(z_i-g_k)$, así que $W'=AWA^\top$ y $B'=ABA^\top$. Entonces $W'^{-1}B'=A^{-\top}W^{-1}A^{-1}ABA^\top=A^{-\top}(W^{-1}B)A^\top$, semejante a $W^{-1}B$: mismos valores propios, y si $W^{-1}Bu=\lambda u$, el vector $A^{-\top}u$ es propio de $W'^{-1}B'$. La proyección $(A^{-\top}u)^\top z'$ es $u^\top z$ más una constante.

**Ejercicio 10.5** ★★☆. Dos grupos normales de varianza $1$ en $\mathbb R$ con medias $\mu_1=0$ y $\mu_2=3$ y probabilidades a priori $\pi_1=0{,}8$ y $\pi_2=0{,}2$. Halla el umbral de la regla de Bayes y su error global.

**Pista.** La regla de la sección 4: asigna al grupo 1 si $(\mu_1-\mu_2)\bigl(x-\frac{\mu_1+\mu_2}2\bigr)>\ln(\pi_2/\pi_1)$.

**Solución.** $-3(x-1{,}5)>\ln0{,}25=-1{,}386$ equivale a $x<1{,}5+0{,}462=1{,}962$. El umbral se corre hacia el grupo menos probable. Los errores son $P(x>1{,}962\mid1)=1-\Phi(1{,}962)=0{,}0249$ y $P(x<1{,}962\mid2)=\Phi(-1{,}038)=0{,}1496$; el error global es $0{,}8\cdot0{,}0249+0{,}2\cdot0{,}1496=0{,}0498$, menor que el $0{,}0668$ de la regla con umbral $1{,}5$, que ignora las probabilidades a priori.

**Ejercicio 10.6** ★★★. Demuestra que, con dos grupos, probabilidades iguales y covarianza común $\Sigma$, la regla lineal de la sección 4 asigna $x$ al grupo de centro más cercano en la distancia de Mahalanobis, y que la frontera es el conjunto de puntos equidistantes en esa distancia.

**Pista.** Calcula $d_M^2(x,\mu_2)-d_M^2(x,\mu_1)$ con $d_M^2(x,\mu)=(x-\mu)^\top\Sigma^{-1}(x-\mu)$.

**Solución.** $d_M^2(x,\mu_2)-d_M^2(x,\mu_1)=-2\mu_2^\top\Sigma^{-1}x+\mu_2^\top\Sigma^{-1}\mu_2+2\mu_1^\top\Sigma^{-1}x-\mu_1^\top\Sigma^{-1}\mu_1=2(\mu_1-\mu_2)^\top\Sigma^{-1}x-(\mu_1-\mu_2)^\top\Sigma^{-1}(\mu_1+\mu_2)=2(\mu_1-\mu_2)^\top\Sigma^{-1}\bigl(x-\tfrac{\mu_1+\mu_2}2\bigr)$. Es positiva si y solo si $x$ está más cerca de $\mu_1$, y es la cantidad del teorema con $\pi_1=\pi_2$. La frontera es el conjunto donde se anula.

**Ejercicio 10.7** ★★★. Con $K=3$ grupos, $\lambda_1=5{,}660$ y $\lambda_2=0{,}584$, calcula la lambda de Wilks y la proporción de la separación que explica el segundo eje, y demuestra que $\Lambda=\det W/\det T$ es $\prod(1+\lambda_k)^{-1}$.

**Pista.** $T=W+B=W^{1/2}(I+C)W^{1/2}$ con $C=W^{-1/2}BW^{-1/2}$.

**Solución.** $\det T=\det W\det(I+C)=\det W\prod_k(1+\lambda_k)$, de donde $\Lambda=\prod(1+\lambda_k)^{-1}=\frac1{6{,}660\cdot1{,}584}=0{,}0948$. La parte del segundo eje es $\lambda_2/(\lambda_1+\lambda_2)=0{,}584/6{,}244=0{,}0935$.

**Ejercicio 10.8** ★★☆. Con `ciudades.py`, calcula para cada indicador la razón $B/W$ de Norte contra Sur, ordénalos y comprueba con `scipy.stats.ttest_ind` que $t^2=(n-2)B/W$. ¿Cuántos indicadores tienen razón mayor que $1$?

**Pista.** Centra y reduce con `df[I].std(ddof=0)`, filtra Norte y Sur y calcula $B_{jj}$ y $W_{jj}$ por grupo.

**Solución.** Solo los tres del clima: temperatura ($5{,}514$), sol ($4{,}301$) y lluvia ($4{,}078$); la mortalidad infantil queda en $0{,}836$. Sus $t$ son $14{,}48$, $12{,}78$ y $-12{,}45$, con $t^2=38\,B/W$ salvo redondeo.

**Ejercicio 10.9** ★★★. Programa la validación cruzada dejando uno fuera de Norte contra Sur con solo NumPy (centros, $W$ y a priori recalculados en cada pliegue) y comprueba que da $0{,}050$ y que las ciudades que fallan son El Helecho y Sauces. Luego agrega 20 columnas de ruido normal estándar generadas con `default_rng(2026)`, matriz de $40\times20$.

**Pista.** En cada pliegue, $\delta_k(x)=x^\top S^{-1}g_k-\tfrac12g_k^\top S^{-1}g_k+\ln(n_k/n)$ con $S=W/(n-2)$.

**Solución.** Los 40 pliegues dan $2$ errores, $0{,}050$, y los dos fallos son El Helecho y Sauces (del Sur, clasificadas como Norte). Con las 20 columnas de ruido el error aparente sigue en $0{,}000$ y el de validación cruzada sube a $0{,}275$ (11 de 40).

## Con la IA

### Prompt para la IA: Revisa mi análisis discriminante

```
Te paso mi análisis discriminante (la tabla con los grupos, los indicadores, cómo los escogí, la regla y los errores que reporto). Revisa, en orden: si el error es el aparente o uno de validación cruzada, y si la selección de indicadores quedó dentro de cada pliegue; cuántos parámetros tiene la regla frente a las observaciones por grupo; si las covarianzas de los grupos son parecidas y si conviene la regla cuadrática o una regularizada; si hay indicadores casi colineales que vuelvan inestable la inversa de $W$; y qué hacer con las observaciones lejanas a todos los centros.
```

## La idea clave

El discriminante de Fisher busca la dirección donde los grupos están lejos en relación con su dispersión interna: el máximo del cociente $u^\top Bu/u^\top Wu$ es el mayor valor propio de $W^{-1}B$, y con dos grupos la dirección es $W^{-1}(g_1-g_2)$. Con normales de la misma covarianza esa dirección es la de la regla de Bayes, cuyo error es $\Phi(-\Delta/2)$; la $T^2$ de Hotelling es $(n-2)\lambda_1$ y la lambda de Wilks es $\prod(1+\lambda_k)^{-1}$. Y el error que se reporta es el de validación cruzada, no el aparente: con 15 indicadores y 40 ciudades el aparente es $0{,}000$ y el honesto $0{,}050$, y con ruido agregado el segundo sube mientras el primero no se mueve.

## Pruébate

### Pruébate

- **¿Qué maximiza el discriminante de Fisher?**
  Respuesta: El cociente $u^\top Bu/u^\top Wu$ entre la dispersión de grupos y la de dentro de la proyección; su máximo es el mayor valor propio de $W^{-1}B$.
- **¿Cuántos ejes canónicos útiles hay con $K$ grupos y $p$ variables?**
  Respuesta: A lo más $\min(p,K-1)$, porque $B$ tiene rango a lo más $K-1$.
- **¿Por qué la dirección de Fisher no es la de la diferencia de medias?**
  Respuesta: Porque $W^{-1}$ descuenta lo que se mueve junto dentro de cada grupo; solo coinciden si $W$ es un múltiplo de la identidad.
- **¿Qué supone la regla lineal de Bayes?**
  Respuesta: Normalidad en cada grupo y la misma covarianza; si las covarianzas difieren la regla es cuadrática.
- **¿Qué relación hay entre la $T^2$ de Hotelling y $\lambda_1$ con dos grupos?**
  Respuesta: $T^2=(n-2)\lambda_1$.
- **¿Por qué el error aparente es optimista?**
  Respuesta: Porque la regla se ajustó con las mismas ciudades que se clasifican; la validación cruzada quita la ciudad antes de ajustar.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es el discriminante regularizado (Friedman) y cómo interpola entre el lineal y el cuadrático?
   Pista: busca «regularized discriminant analysis Friedman 1989 shrinkage covariance».
2. ¿Qué dice la comparación de Efron sobre la eficiencia del discriminante frente a la logística cuando los datos no son normales?
   Pista: busca «logistic regression versus linear discriminant analysis efficiency Efron».
3. ¿Por qué la validación cruzada dejando uno fuera tiene poco sesgo pero mucha varianza, y cómo la corrige el bootstrap .632?
   Pista: busca «leave-one-out versus k-fold cross-validation bias variance».
4. ¿Cómo se elige el rango del discriminante reducido y qué es el ACP supervisado?
   Pista: busca «reduced-rank linear discriminant analysis Hastie Tibshirani».
5. ¿Cómo se prueba la igualdad de las matrices de covarianza (prueba M de Box) y qué tan sensible es a la normalidad?
   Pista: busca «Box M test equality of covariance matrices sensitivity non-normality».

## Para saber más

### Para saber más

- [Linear discriminant analysis](https://en.wikipedia.org/wiki/Linear_discriminant_analysis) · el método con la derivación de Fisher y de la regla de Bayes, en inglés
- [Linear and quadratic discriminant analysis (scikit-learn)](https://scikit-learn.org/stable/modules/lda_qda.html) · LinearDiscriminantAnalysis, QuadraticDiscriminantAnalysis y la proyección, en inglés
- [lda (paquete MASS de R)](https://stat.ethz.ch/R-manual/R-devel/library/MASS/html/lda.html) · documentación de lda con la opción CV = TRUE, en inglés
- [Hotelling's T-squared distribution](https://en.wikipedia.org/wiki/Hotelling%27s_T-squared_distribution) · la T^2 y su relación con la F, en inglés
- [Cross-validation (statistics)](https://en.wikipedia.org/wiki/Cross-validation_%28statistics%29) · dejar uno fuera y K pliegues, en inglés
- [An Introduction to Statistical Learning](https://www.statlearning.com/) · el capítulo 4 trata el discriminante lineal y cuadrático, libro gratuito en inglés de James, Witten, Hastie y Tibshirani
