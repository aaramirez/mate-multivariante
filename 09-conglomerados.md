---
titulo: "Análisis de conglomerados"
curso: "Análisis multivariante"
posicion: "Capítulo 09 de 11"
url: https://aaramirez.github.io/mate-multivariante/09-conglomerados.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Análisis de conglomerados

*Con los quince indicadores estandarizados, el método de Ward reparte las 60 ciudades en tres grupos de 24, 17 y 19: las 24 cálidas y secas del Norte y del Centro pobre, las 17 grandes y caras (con 11 626 de los 20 002 miles de habitantes del país) y las 19 frescas y lluviosas del Sur. La inercia total de la nube es 900; el reparto deja 447,43 entre los grupos y 452,57 dentro de ellos, así que tres grupos guardan el 49,7 % de lo que separa a las ciudades. Con cuatro grupos aparecen tres metrópolis aparte (La Capital, Vista Hermosa y Lago Hondo), y el enlace simple, en cambio, junta 58 ciudades en un solo grupo. Este capítulo explica qué es una partición y una jerarquía, qué distancia usar con datos binarios y mixtos, por qué agrupar con los ejes tiene un precio, cómo se construye un dendrograma, el teorema de Huygens que reparte la inercia, por qué Ward fusiona lo que menos pierde y cómo k-medias baja la inercia de dentro en cada paso, sin garantía de llegar al mínimo.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-multivariante/09-conglomerados.html.

El material de Matemática está en proceso de curado: puede tener errores.

Hasta aquí el curso proyectó la nube de ciudades para mirarla en el plano principal del [cap. 4](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html). **Agrupar** decide qué ciudades se parecen lo bastante para llamarlas un grupo, sin que nadie diga de antemano cuáles. De los capítulos anteriores se usa la tabla $Z$ de [centrar y reducir](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html), la inercia y la proyección del [cap. 2](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html) y el ACP (análisis de componentes principales) del [cap. 4](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html). Aquí la **inercia** es la suma de cuadrados de la nube respecto de su centro de gravedad $g$, con peso 1 por ciudad: la inercia total de $Z$ es $n\,p=60\cdot15=900$, que es $n$ veces los $15$ del cap. 2 (donde cada ciudad pesaba $1/n$).

> **Imagínalo así.** Un librero tiene seiscientos libros sin clasificar. Puede repartirlos en cajas de una vez, o juntar primero los dos más parecidos, luego un libro con una pila, luego dos pilas, hasta un solo montón, y mirar después cuándo convenía detenerse. Lo primero es una **partición**; lo segundo, una **jerarquía**.

## Particiones y jerarquías

Sea $\Omega$ el conjunto de las $n=60$ ciudades.

**Definición 9.1** (partición y jerarquía). Una **partición** (*partition*) en $k$ grupos es una familia $P=\{C_1,\dots,C_k\}$ de subconjuntos no vacíos de $\Omega$, disjuntos dos a dos, cuya unión es $\Omega$. Una **jerarquía de particiones** (*hierarchy*) es una sucesión $P_n,P_{n-1},\dots,P_1$ donde $P_n$ tiene $n$ grupos de una ciudad, $P_1=\{\Omega\}$ y cada $P_{k-1}$ sale de $P_k$ **uniendo dos** de sus grupos. Si a cada unión se le asigna una **altura** $h$ que no baja (cada unión queda al menos tan alta como las anteriores), la jerarquía queda **indexada** y se dibuja como un **dendrograma** (*dendrogram*): un árbol cuyas hojas son las ciudades y cuyas uniones están a su altura.

Una jerarquía con $n$ hojas tiene exactamente $n-1$ uniones y contiene $n$ particiones, una para cada $k$. Cortar el dendrograma con una recta horizontal da una de ellas: los grupos son las ramas que la recta cruza. La diferencia con una partición suelta es que las de una jerarquía están **anidadas**: cada grupo de $P_{k-1}$ contiene grupos enteros de $P_k$, nunca los parte.

**Ejemplo 9.2** (particiones anidadas y no anidadas). Con las ocho ciudades de la figura, {Dunas, Los Cactus, Arenal}, {Puerto Alba, Tres Ríos} y {Ventisca, Puerto Frío, Cumbres} es una partición en $k=3$. Unir la segunda con la tercera da una partición en $k=2$ anidada con ella. Una en dos grupos que separe a Dunas de Los Cactus **no** lo está: parte uno de sus grupos y no es un corte del mismo dendrograma.

*Diagrama: **Una partición y una jerarquía.** A la izquierda, ocho ciudades en el plano principal repartidas en tres grupos (Dunas, Los Cactus y Arenal; Puerto Alba y Tres Ríos; Ventisca, Puerto Frío y Cumbres). A la derecha, el dendrograma de Ward de las mismas ocho ciudades con tres cortes, $k=2$, $3$ y $4$: cada corte es una partición y todas están anidadas.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/09-conglomerados.html#09-diagrama-1))

¿Por qué no buscar sencillamente la mejor partición? Porque son demasiadas. Las particiones de 60 ciudades en solo dos grupos son $2^{59}-1=576\,460\,752\,303\,423\,487$, unos $5{,}8\times10^{17}$, y con tres grupos hay muchísimas más. Ningún método las revisa todas: los de este capítulo son **recetas** que construyen una partición razonable (las jerarquías, por uniones; k-medias, mejorando una partición paso a paso). Qué optimiza cada receta, y qué se pierde, es el hilo del capítulo.

## Distancias y similaridades, también para datos binarios y mixtos

Todo método de agrupación parte de una medida de cuán parecidas son dos ciudades. Con indicadores numéricos se usa la distancia euclídea sobre $Z$, o la de Mahalanobis si se quiere descontar las correlaciones: ambas están en el [cap. 1](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html), y la elección cambia los grupos. Con las tres marcas de las ciudades (`metro`, `puerto` y `capital_regional`, valores 0 o 1) hace falta otra cosa, porque restar ceros y unos no mide parecido.

**Datos binarios.** Dos ciudades, $x$ y $y$, con $p$ marcas cada una, se resumen en una tabla de $2\times2$ con el número de marcas $a$ que ambas tienen, $b$ que solo tiene la primera, $c$ que solo tiene la segunda y $d$ que ninguna tiene, con $a+b+c+d=p$. Los coeficientes de **similaridad** (*similarity*, mayor cuanto más parecidas) más usados son:

$$
S_{sm}=\frac{a+d}{p},\qquad S_{J}=\frac{a}{a+b+c},\qquad S_{D}=\frac{2a}{2a+b+c}.\tag{9.1}
$$

La **concordancia simple** (*simple matching*) cuenta igual las coincidencias de presencia y de ausencia; el coeficiente de **Jaccard** (*Jaccard index*) ignora los dobles ceros; el de **Dice** da doble peso a las presencias comunes. La diferencia importa cuando «ausente» no informa. La Capital tiene metro y capital regional y Vista Hermosa ninguna: $a=0,b=2,c=0,d=1$, $S_{sm}=1/3$ y $S_J=0$. Dunas y Ventisca no tienen ninguna marca: $d=3$, $S_{sm}=1$ y $S_J$ ni está definido. Como 43 de las 60 ciudades no tienen ninguna marca, la concordancia simple las vuelve idénticas entre sí por lo que no tienen; Jaccard no.

*Diagrama: **La tabla de $2\times2$ y los coeficientes.** A la izquierda, $a$, $b$, $c$ y $d$ con las fórmulas de [(9.1)](https://aaramirez.github.io/mate-multivariante/09-conglomerados.html#eq:mv09-binarios). A la derecha, tres pares de ciudades con sus marcas (metro, puerto, capital regional): La Capital y Vista Hermosa (concordancia $0{,}333$, Jaccard $0$), Dunas y Ventisca (concordancia $1$, Jaccard indefinido) y Puerto Alba y Puerto Frío ($a=2,b=1$: $0{,}667$ y $0{,}667$).* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/09-conglomerados.html#09-diagrama-3))

La concordancia simple es una distancia euclídea disfrazada, y eso permite usarla con Ward.

**Proposición 9.3** (la concordancia simple es euclídea). Para $x,y\in\{0,1\}^p$, $\ \|x-y\|^2=b+c=p\,(1-S_{sm})$. Por tanto $1-S_{sm}=\|x-y\|^2/p$ y $\sqrt{1-S_{sm}}$ es una distancia euclídea (la de $x/\sqrt p$ a $y/\sqrt p$).

**Demostración · [Proposición 9.3](https://aaramirez.github.io/mate-multivariante/09-conglomerados.html#mv09-sm-euclidea).** En cada coordenada $(x_j-y_j)^2$ vale 1 si las marcas difieren y 0 si coinciden. Las que difieren son las $b$ en que $x_j=1,y_j=0$ y las $c$ en que $x_j=0,y_j=1$, así que $\|x-y\|^2=b+c$. Como $a+b+c+d=p$, $b+c=p-(a+d)=p\,(1-S_{sm})$. $\blacksquare$

∎

**Datos mixtos.** El **coeficiente de Gower** (*Gower's coefficient*) promedia, variable por variable, un parecido entre 0 y 1: para una numérica con rango $R_j$ (máximo menos mínimo), $s_{ii'j}=1-|x_{ij}-x_{i'j}|/R_j$; para una binaria o categórica, $1$ si coinciden y $0$ si no. La similaridad es $S_{ii'}=\frac1p\sum_j s_{ii'j}$ y la distancia, $d=\sqrt{1-S}$. Con 15 indicadores y 3 marcas, $p=18$: la ciudad más parecida a La Capital es Sauces ($S=0{,}822$), luego Los Robles ($0{,}766$), Puerto Alba ($0{,}736$) y Vista Hermosa ($0{,}729$).

**Proposición 9.4** (la distancia de Gower es euclídea). Si ninguna variable tiene datos faltantes, $d=\sqrt{1-S}$ es una distancia euclídea: existe una configuración de puntos $\varphi_i$ con $d_{ii'}=\|\varphi_i-\varphi_{i'}\|/\sqrt2$.

**Demostración · [Proposición 9.4](https://aaramirez.github.io/mate-multivariante/09-conglomerados.html#mv09-gower).** Basta ver que cada parecido por variable es un producto interno de vectores asociados a las ciudades; entonces $S$, su promedio, también lo es. Para una variable categórica con modalidades $m$, $s=\sum_m\mathbf 1[x=m]\,\mathbf 1[y=m]$ es el producto interno de los vectores indicadores. Para una numérica con valores en $[0,R]$ (se resta el mínimo), $|x-y|=\int_0^R\bigl|\mathbf 1[x>t]-\mathbf 1[y>t]\bigr|\,dt$, y para $u,v\in\{0,1\}$ vale $1-|u-v|=uv+(1-u)(1-v)$; así

$$
1-\frac{|x-y|}{R}=\frac1R\int_0^R\Bigl(\mathbf 1[x>t]\,\mathbf 1[y>t]+\mathbf 1[x\le t]\,\mathbf 1[y\le t]\Bigr)dt,
$$

un producto interno en $L^2[0,R]$. Con los vectores $\varphi_i$ así formados (concatenados y reescalados por $1/\sqrt p$), $S_{ii'}=\langle\varphi_i,\varphi_{i'}\rangle$ y $S_{ii}=1$, de donde $\|\varphi_i-\varphi_{i'}\|^2=S_{ii}+S_{i'i'}-2S_{ii'}=2(1-S_{ii'})$. $\blacksquare$

∎

Ward supone distancias euclídeas, y la proposición garantiza que las de Gower lo son. Con las 18 variables, Ward sobre $\sqrt{1-S}$ da $k=3$ grupos de 22, 21 y 17, distintos de los de $Z$ (24, 19 y 17): tres marcas más ya cambian el reparto. El enlace promedio sobre la misma distancia da 57, 2 y 1: el método importa tanto como la distancia.

## El análisis de conglomerados y el análisis factorial: usar los ejes para agrupar

Un camino frecuente es hacer primero el ACP y agrupar después con las coordenadas de las ciudades en los primeros $q$ ejes, $F_{i1},\dots,F_{iq}$, en vez de usar los 15 indicadores. Dos razones: los últimos ejes suelen ser ruido, y descartarlo estabiliza los grupos; y el plano permite *ver* los grupos. Hay que saber qué se pierde.

**Proposición 9.5** (distancias en los primeros ejes). Sea $F=ZU$ con $U$ ortogonal (las coordenadas en los 15 ejes principales). Entonces, para dos ciudades, $\|F_i-F_{i'}\|=\|Z_i-Z_{i'}\|$ con los $p$ ejes, y con solo $q<p$ ejes,

$$
d_q^2(i,i')=\sum_{k\le q}(F_{ik}-F_{i'k})^2=d^2(i,i')-\sum_{k>q}(F_{ik}-F_{i'k})^2\ \le\ d^2(i,i').\tag{9.2}
$$

**Demostración · [Proposición 9.5](https://aaramirez.github.io/mate-multivariante/09-conglomerados.html#mv09-ejes).** Una matriz ortogonal conserva la norma: $\|(Z_i-Z_{i'})U\|^2=(Z_i-Z_{i'})UU^\top(Z_i-Z_{i'})^\top=\|Z_i-Z_{i'}\|^2$. Escribir ese cuadrado coordenada por coordenada y pasar al otro miembro los términos $k>q$ da [(9.2)](https://aaramirez.github.io/mate-multivariante/09-conglomerados.html#eq:mv09-trunca); todos son cuadrados, luego no negativos. $\blacksquare$

∎

Así, Ward sobre los 15 ejes es **exactamente** Ward sobre $Z$ (la rotación no cambia distancias), y con $q<p$ ejes las distancias solo se encogen: dos ciudades parecidas en los ejes retenidos pueden diferir en los descartados. Si eso es ruido, mejor; si es estructura, se pierde.

*Diagrama: **El plano principal con los tres grupos de Ward.** Las 60 ciudades en el plano de los ejes 1 y 2 (78,3 % de la inercia), coloreadas por grupo y con el contorno de su región; los grupos se distinguen en gran parte, pero se tocan en los bordes porque los separan también ejes que el plano no muestra. A la derecha, Ward con $k=3$ sobre los primeros $q$ ejes: con $q=2$ solo coinciden 39 ciudades de 60 con la partición completa y la inercia dentro sube de $452{,}57$ a $495{,}48$; con $q=3$, 52 y $464{,}32$; con $q=5$ (92,7 % de la inercia), las 60 y $452{,}57$.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/09-conglomerados.html#09-diagrama-5))

Con las ciudades, el plano 1-2 guarda el 78,3 % de la inercia y los grupos de Ward se distinguen en gran parte en el eje 1 (desarrollo) y el 2 (clima norte-sur); pero agrupar **en** el plano da, para $k=3$, tamaños 40, 14 y 6 y una inercia dentro de $495{,}48$ (medida en los 15 indicadores), contra $452{,}57$. Con 3 ejes (86,9 %), 52 ciudades de 60 caen en su grupo; con 5 (92,7 %), las 60: los ejes 6 a 15 no cambian nada. Dos reglas: agrupar con los ejes que el ACP retiene como señal (el criterio de Kaiser da 3 componentes y el análisis paralelo, 2; para agrupar conviene ser más generoso), y usar el plano como **ayuda para interpretar**, no como el espacio donde se decide. Un grupo que se ve partido en el plano puede estar unido en ejes que no se dibujan.

## Construcción ascendente de jerarquías: enlace simple, completo y promedio

La **clasificación ascendente jerárquica** (CAH, *agglomerative hierarchical clustering*) construye el dendrograma de abajo hacia arriba. Se empieza con $n$ grupos de una ciudad; se calcula una **disimilitud** (*dissimilarity*) $\delta(A,B)$ entre cada par de grupos; se unen los dos más cercanos, a una altura que es su $\delta$; se recalcula $\delta$ del grupo nuevo a los demás; y se repite hasta quedar uno solo. Son $n-1$ uniones.

*Diagrama: **La clasificación ascendente jerárquica en seis pasos.** De 60 grupos de una ciudad a la tabla de disimilitudes, al par más cercano, a la unión (con su altura), a la actualización por Lance-Williams y, mientras quede más de un grupo, de vuelta a buscar el par más cercano; al final, el dendrograma con sus 59 uniones. El método (simple, completo, promedio o Ward) solo cambia la fórmula del paso 5.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/09-conglomerados.html#09-diagrama-2))

Falta decir cómo se mide la distancia entre **grupos**. Con $d$ la distancia entre ciudades, tres definiciones clásicas:

- **Enlace simple** (*single linkage*): $\delta(A,B)=\min_{a\in A,\,b\in B}d(a,b)$, el par más cercano.
- **Enlace completo** (*complete linkage*): $\delta(A,B)=\max_{a\in A,\,b\in B}d(a,b)$, el par más lejano.
- **Enlace promedio** (*average linkage*, UPGMA, por *unweighted pair group method with arithmetic mean*): $\delta(A,B)=\frac1{|A||B|}\sum_{a\in A}\sum_{b\in B}d(a,b)$, la media de todos los pares.

Las tres se actualizan sin volver a mirar los datos, con la fórmula de **Lance y Williams**. Si $A$ y $B$ se unen y $K$ es otro grupo, con tamaños $n_a,n_b,n_k$:

$$
\delta(K,A\cup B)=\alpha_a\,\delta(K,A)+\alpha_b\,\delta(K,B)+\beta\,\delta(A,B)+\gamma\,\bigl|\delta(K,A)-\delta(K,B)\bigr|.\tag{9.3}
$$

Se cumple [(9.3)](https://aaramirez.github.io/mate-multivariante/09-conglomerados.html#eq:mv09-lw) (se enuncia; el ejercicio 4 la comprueba en tres casos) con $\alpha_a=\alpha_b=\tfrac12,\ \beta=0,\ \gamma=-\tfrac12$ para el enlace simple (da el mínimo); con $\gamma=+\tfrac12$ para el completo (da el máximo); con $\alpha_a=n_a/(n_a+n_b)$, $\alpha_b=n_b/(n_a+n_b)$, $\beta=\gamma=0$ para el promedio, y con $\alpha_a=\frac{n_k+n_a}{n_a+n_b+n_k}$, $\alpha_b=\frac{n_k+n_b}{n_a+n_b+n_k}$, $\beta=-\frac{n_k}{n_a+n_b+n_k}$ para Ward (sección 6). Por eso el algoritmo cabe en una tabla de $n\times n$ que se va encogiendo.

> **Laboratorio interactivo: El dendrograma que se corta: mueve la altura de corte y mira los grupos de ciudades en el plano principal**
>
> Las 60 ciudades con Ward sobre los 15 indicadores estandarizados. Arrastras la línea de corte del dendrograma (o los deslizadores de $h$ y de $k$) y el plano principal se colorea con los grupos que salen; la lectura da, para cada corte, los tamaños, la composición por región y las inercias $W$, $B$ y $R^2$. ¿En qué altura aparecen las tres metrópolis como grupo aparte? ¿Dónde está el mayor salto entre alturas consecutivas y a qué $k$ corresponde? ¿Qué grupo de $k=3$ se parte primero al subir $k$ a 4?
>
> Arrastra la línea de corte del dendrograma hacia arriba o hacia abajo (o usa los deslizadores). Cada grupo tiene su color y el mismo color en el plano principal del cap. 4, donde las ciudades de un grupo quedan juntas. Toca o pasa el ratón sobre una ciudad del plano para ver su nombre.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/09-conglomerados.html#09-lab-1

El enlace simple tiene un defecto célebre. Como solo mira el par más cercano, una **cadena** de ciudades en que cada una está cerca de la siguiente basta para unir dos nubes lejanas (el **efecto cadena**, *chaining*). El enlace completo hace lo contrario: exige que *todas* estén cerca y por eso corta en grupos compactos de diámetro parecido, aunque a veces parta una nube natural. El promedio queda entre los dos. Con las 60 ciudades y $k=3$ los tamaños de los grupos son:

| método | tamaños | inercia dentro $W$ | $R^2$ |
|---|---|---|---|
| simple | 58, 1, 1 | 783,22 | 0,130 |
| completo | 30, 27, 3 | 506,46 | 0,437 |
| promedio | 57, 2, 1 | 713,41 | 0,207 |
| Ward | 24, 19, 17 | 452,57 | 0,497 |

Con $k=4$, el enlace simple aísla a La Capital, Vista Hermosa y Lago Hondo y mete a todas las demás en un grupo, porque entre dos ciudades cualesquiera del resto hay una cadena de ciudades cercanas. La **correlación cofenética** (*cophenetic correlation*), entre $d(i,i')$ y la altura a la que $i$ e $i'$ quedan juntas, mide cuánto del árbol refleja las distancias: 0,708 para el promedio, 0,608 para el simple, 0,531 para Ward y 0,509 para el completo. Una cofenética alta no hace útiles los grupos: Ward tiene los mejores grupos y no la mejor cofenética.

*Diagrama: **Los enlaces.** Arriba, la disimilitud entre dos grupos $A$ y $B$ para el enlace simple (el par más cercano), el completo (el más lejano), el promedio (todos los pares) y Ward (los centros, con pesos). Abajo, los tamaños de los tres grupos de $k=3$ con las 60 ciudades: 58, 1 y 1 (simple); 30, 27 y 3 (completo); 57, 2 y 1 (promedio); 24, 19 y 17 (Ward).* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/09-conglomerados.html#09-diagrama-6))

*Diagrama: **El dendrograma de Ward de las 60 ciudades.** Las ramas se colorean con los tres grupos del corte en $k=3$ (24, 17 y 19 ciudades); las líneas punteadas marcan los cortes en 2, 3, 4 y 5 grupos. Las últimas uniones están a las alturas $10{,}42$ (de 4 a 3 grupos), $17{,}55$ (de 3 a 2) y $24{,}23$ (de 2 a 1). Debajo de cada hoja, la región de la ciudad.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/09-conglomerados.html#09-diagrama-4))

> **Laboratorio interactivo: Enlace simple, completo y Ward sobre la misma nube: mira el efecto cadena del enlace simple**
>
> Los tres métodos agrupan **la misma** nube con el mismo $k$. Puedes elegir las 60 ciudades (con los 15 indicadores, dibujadas en el plano principal) o una nube sintética de dos nubes de 30 puntos con un puente de puntos entre ellas, cuyo número mueves con un deslizador. Primero apuesta qué hará el enlace simple con $k=3$ y las ciudades y luego pulsa «Revelar». ¿Con cuántos puntos en el puente empieza el enlace simple a pegar las dos nubes? ¿Qué hace el completo con el mismo puente?
>
> Los tres paneles agrupan exactamente la misma nube con el mismo k. Con las ciudades, los grupos se calculan con los 15 indicadores estandarizados y se dibujan en el plano principal. La nube sintética son dos nubes de 30 puntos y un puente de puntos entre ellas: no son ciudades, se construye aquí con la semilla.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/09-conglomerados.html#09-lab-2

## El teorema de Huygens: inercia total = inercia entre + inercia dentro

Toda partición reparte la inercia en dos pedazos. Sea $P=\{C_1,\dots,C_k\}$ con $n_h$ ciudades en $C_h$ y centro $g_h=\frac1{n_h}\sum_{i\in C_h}x_i$; sea $g$ el centro global (aquí $g=0$, porque $Z$ está centrada). Se definen

$$
T=\sum_{i}\|x_i-g\|^2,\qquad W=\sum_{h=1}^k\sum_{i\in C_h}\|x_i-g_h\|^2,\qquad B=\sum_{h=1}^kn_h\,\|g_h-g\|^2 ,\tag{9.4}
$$

la inercia **total**, la **dentro** de los grupos (*within*) y la **entre** los grupos (*between*, la inercia de la nube de los $k$ centros, cada uno con el peso de su grupo).

**Teorema 9.6** (Huygens). Para toda partición, $T=B+W$.

**Demostración · [Teorema 9.6](https://aaramirez.github.io/mate-multivariante/09-conglomerados.html#mv09-huygens).** Para una ciudad $i$ del grupo $C_h$ se suma y se resta $g_h$: $x_i-g=(x_i-g_h)+(g_h-g)$, y

$$
\|x_i-g\|^2=\|x_i-g_h\|^2+\|g_h-g\|^2+2\,\langle x_i-g_h,\ g_h-g\rangle .
$$

Se suma sobre $i\in C_h$. El último término da $2\bigl\langle\sum_{i\in C_h}(x_i-g_h),\,g_h-g\bigr\rangle=0$, porque $\sum_{i\in C_h}(x_i-g_h)=n_hg_h-n_hg_h=0$ (el centro de un grupo es el punto respecto del cual la suma de las desviaciones se anula). Queda $\sum_{i\in C_h}\|x_i-g\|^2=\sum_{i\in C_h}\|x_i-g_h\|^2+n_h\|g_h-g\|^2$. Sumando sobre los $k$ grupos, el primer miembro es $T$ y el segundo es $W+B$. $\blacksquare$

∎

Es el teorema de Pitágoras de la estadística: la distancia de cada ciudad a $g$ se parte en un tramo *dentro* de su grupo y otro *entre* el centro del grupo y el global, y los productos cruzados se anulan. Vale con cualquier peso positivo por ciudad (con $1/n$ es la inercia del cap. 2) y con cualquier métrica euclídea.

*Diagrama: **Huygens.** A la izquierda, un punto $x$ con el centro de su grupo $g_1$ y el centro global $g$: $\|x-g\|^2$ se parte en lo de dentro, $\|x-g_1\|^2$, lo de entre, $\|g_1-g\|^2$, y un producto cruzado que suma 0 sobre el grupo. A la derecha, los 900 de inercia total de las 60 ciudades partidos en $B$ y $W$ para $k=1,\dots,6$: con $k=3$, $447{,}43$ y $452{,}57$ ($R^2=0{,}497$); la barra mide siempre lo mismo.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/09-conglomerados.html#09-diagrama-7))

La razón $R^2=B/T$ (*proportion of inertia explained*) dice qué fracción de las diferencias entre ciudades queda entre los grupos. Con las 60 ciudades y los cortes de Ward:

| $k$ | tamaños | $W$ | $B$ | $R^2$ |
|---|---|---|---|---|
| 1 | 60 | 900,00 | 0 | 0 |
| 2 | 43, 17 | 606,51 | 293,49 | 0,326 |
| 3 | 24, 19, 17 | 452,57 | 447,43 | 0,497 |
| 4 | 24, 19, 14, 3 | 398,29 | 501,71 | 0,557 |
| 5 | 19, 18, 14, 6, 3 | 347,54 | 552,46 | 0,614 |

Por grupo, con $k=3$, la inercia dentro es 189,41 (las 24 cálidas), 153,47 (las 17 grandes y caras) y 109,69 (las 19 frescas): el grupo más heterogéneo es el primero.

**Corolario 9.7** (refinar baja la inercia de dentro). Si $P'$ refina a $P$ (cada grupo de $P'$ está dentro de uno de $P$), entonces $W(P')\le W(P)$ y $B(P')\ge B(P)$. En particular, $W$ no puede servir para elegir $k$: siempre baja al subir $k$, hasta $0$ con $n$ grupos.

**Demostración · [Corolario 9.7](https://aaramirez.github.io/mate-multivariante/09-conglomerados.html#mv09-refina).** Un grupo $C$ de $P$ se parte en subgrupos $C_1,\dots,C_m$ de $P'$. Aplicando Huygens al conjunto $C$ como si fuera toda la nube, su inercia respecto de su centro es la suma de las inercias de los $C_j$ respecto de sus centros más la inercia entre esos centros, que es no negativa. Sumando sobre los grupos de $P$ resulta $W(P)=W(P')+(\text{algo}\ge0)$. Como $T=B+W$ no cambia, $B$ sube lo mismo. $\blacksquare$

∎

Por eso $k$ se elige mirando **cuánto cuesta cada paso**: se corta donde un grupo más deja de pagar, el salto entre alturas del dendrograma.

> **Laboratorio interactivo: Huygens en vivo: pasa ciudades de un grupo a otro y mira cómo la inercia entre y la de dentro se reparten una inercia total que no cambia**
>
> Partes de los grupos de Ward (con $k$ de 2 a 5), eliges una ciudad en el plano o en la lista, apuestas qué hará $W$ (¿sube, baja o no cambia?) y la pasas a otro grupo. La barra de abajo mide siempre 900 y la lectura compara el cambio medido con el que predice la fórmula del ejercicio 5. ¿Hay alguna ciudad que, al moverla con $k=3$, baje $W$? ¿Y con $k=4$? ¿Qué cuesta más, mover La Capital al grupo de las 24 o una ciudad del borde?
>
> Toca una ciudad del plano (o elígela en la lista), apuesta qué hará W y pulsa el grupo al que la quieres pasar. La barra de abajo mide siempre 900: lo que W gana, B lo pierde. Los grupos se calculan con los 15 indicadores; el plano es solo la vista.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/09-conglomerados.html#09-lab-3

## El método de Ward y por qué minimiza la pérdida de inercia entre grupos

Ahora se puede decir qué debe optimizar una jerarquía: cada unión debería perder lo menos posible de lo que separa a los grupos. Como $T=B+W$ es constante, **perder $B$ es ganar $W$**: unir dos grupos nunca baja $W$ (corolario anterior) y nunca sube $B$. El **método de Ward** (1963) une, en cada paso, el par de grupos cuya unión **aumenta menos** la inercia dentro, es decir, que hace perder menos inercia entre. Ese costo tiene una fórmula cerrada que solo usa los centros.

**Teorema 9.8** (el costo de una unión en el método de Ward). Si se unen dos grupos $A$ y $A'$ de tamaños $n_a,n_{a'}$ y centros $g_a,g_{a'}$, la inercia dentro aumenta en

$$
\Delta I(A,A')=\frac{n_a\,n_{a'}}{n_a+n_{a'}}\,\|g_a-g_{a'}\|^2 .\tag{9.5}
$$

**Demostración · [Teorema 9.8](https://aaramirez.github.io/mate-multivariante/09-conglomerados.html#mv09-ward).** Sea $C=A\cup A'$, con centro $g_c=\frac{n_ag_a+n_{a'}g_{a'}}{n_a+n_{a'}}$. El aumento es la inercia de $C$ respecto de $g_c$ menos las de $A$ respecto de $g_a$ y de $A'$ respecto de $g_{a'}$. Por Huygens aplicado al grupo $A$ y al punto $g_c$ (la misma cuenta que la demostración anterior, con $g_c$ en lugar del centro global), $\sum_{i\in A}\|x_i-g_c\|^2=\sum_{i\in A}\|x_i-g_a\|^2+n_a\|g_a-g_c\|^2$, y lo mismo para $A'$. Entonces

$$
\Delta I=n_a\|g_a-g_c\|^2+n_{a'}\|g_{a'}-g_c\|^2 .
$$

Como $g_a-g_c=\frac{n_{a'}}{n_a+n_{a'}}(g_a-g_{a'})$ y $g_{a'}-g_c=\frac{n_a}{n_a+n_{a'}}(g_{a'}-g_a)$,

$$
\Delta I=\frac{n_an_{a'}^2+n_{a'}n_a^2}{(n_a+n_{a'})^2}\|g_a-g_{a'}\|^2=\frac{n_an_{a'}}{n_a+n_{a'}}\|g_a-g_{a'}\|^2. \qquad\blacksquare
$$

∎

La fórmula [(9.5)](https://aaramirez.github.io/mate-multivariante/09-conglomerados.html#eq:mv09-ward) dice dos cosas. La primera, que el costo crece con la distancia entre los centros: unir grupos lejanos cuesta. La segunda, que el factor $\frac{n_an_{a'}}{n_a+n_{a'}}$ crece con los tamaños: con la misma distancia entre centros, unir dos grupos de 20 ciudades cuesta $10\,d^2$, y dos de una sola cuesta $0{,}5\,d^2$. Los grupos grandes se unen tarde y los chicos temprano, y por eso Ward tiende a dar grupos de tamaño parecido. Cada vez que $A$ y $A'$ se unen, $W$ sube $\Delta I$ y $B$ baja $\Delta I$.

*Diagrama: **Lo que cuesta cada unión.** A la izquierda, dos grupos con sus tamaños y centros y la fórmula [(9.5)](https://aaramirez.github.io/mate-multivariante/09-conglomerados.html#eq:mv09-ward), con una tabla del factor $n_an_{a'}/(n_a+n_{a'})$ (para $1+1$, $0{,}5$; para $20+20$, $10$). A la derecha, la inercia entre que se pierde en las últimas seis uniones de las 60 ciudades: $41{,}58$; $43{,}81$; $50{,}75$; $54{,}28$; $153{,}94$ y $293{,}49$. Pasar de 4 a 3 grupos cuesta $54{,}28$, y de 3 a 2, casi el triple.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/09-conglomerados.html#09-diagrama-8))

En el dendrograma se dibuja como altura $h=\sqrt{2\,\Delta I}$ (la convención de `scipy`), de modo que $\Delta I=h^2/2$. Con las ciudades, las últimas tres uniones son: tres metrópolis con el grupo de 14 ciudades medianas ($n_a=14$, $n_{a'}=3$, $d^2=21{,}97$, $\Delta I=54{,}28$, $h=10{,}42$); el grupo de 24 con el de 19 ($d^2=14{,}52$, $\Delta I=153{,}94$, $h=17{,}55$); y por último los 43 con las 17 ($d^2=24{,}09$, $\Delta I=293{,}49$, $h=24{,}23$). Entre 10,42 y 17,55 hay un salto de $7{,}13$, el mayor del árbol, y por eso se corta en tres grupos; con $k=4$, el cuarto son La Capital, Vista Hermosa y Lago Hondo, las más extremas del eje 1. Los tres grupos de $k=3$ no son las regiones: el segundo reúne 9 ciudades del Centro, 4 del Norte y 4 del Sur con ingreso alto y alquiler caro.

Ward pierde lo menos posible **en cada paso**; eso no hace óptima la partición de $k$ grupos (es un algoritmo voraz, *greedy*), y la sección siguiente la mejora. Además favorece grupos redondos y de tamaño parecido, y con nubes alargadas puede partir lo que está unido. La fórmula de Lance-Williams para Ward se comprueba con tres ciudades (Arenal, Bahía Seca y Cardonal), dos (Dunas y El Salitre) y un tercer grupo de cuatro (Puerto Alba, Punta Coral, Río Seco y Sabanal): unirlo con los otros dos cuesta $15{,}0919$ calculado con los centros y $15{,}0919$ con la fórmula.

## Particiones por k-medias y la consolidación de la jerarquía

La jerarquía no se rehace: una ciudad unida mal en un paso temprano se queda ahí. El método de **k-medias** (*k-means*) baja directamente la inercia dentro para un $k$ dado. Para una partición $P$ y $k$ puntos $c_1,\dots,c_k$ (los centros) se define

$$
J(P,c)=\sum_{h=1}^k\sum_{i\in C_h}\|x_i-c_h\|^2 ,\tag{9.6}
$$

que, cuando los $c_h$ son los centros de gravedad, es justamente $W$. El algoritmo de **Lloyd** alterna dos pasos desde $k$ centros iniciales (por ejemplo, $k$ ciudades elegidas al azar):

1. **Asignar**: cada ciudad pasa al grupo del centro más cercano.
2. **Recalcular**: cada centro pasa al centro de gravedad de su grupo.

Se repite hasta que ninguna ciudad cambie de grupo. Cada paso tiene su demostración de que no empeora, y de ahí sale el teorema.

*Diagrama: **k-medias.** A la izquierda, el algoritmo de Lloyd: elegir $k$ centros, asignar, recalcular y repetir mientras algún grupo cambie. A la derecha, $W$ después de cada paso con $k=3$ desde tres semillas: la 2026 baja de $601{,}38$ a $452{,}41$ en tres pasos; la 42, a $452{,}31$ en seis; la 84 termina en $701{,}00$. La partición de Ward con $k=3$ tiene $452{,}57$.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/09-conglomerados.html#09-diagrama-9))

**Teorema 9.9** (k-medias baja la inercia y termina). Cada paso del algoritmo de Lloyd deja $J$ igual o menor. Si en un paso algún grupo cambia, $J$ baja estrictamente (con la regla de que una ciudad empatada se queda en su grupo). Por tanto el algoritmo termina en un número finito de pasos, en una partición que es un **punto fijo**: sus centros son los centros de gravedad de sus grupos y cada ciudad está en el grupo de su centro más cercano.

**Demostración · [Teorema 9.9](https://aaramirez.github.io/mate-multivariante/09-conglomerados.html#mv09-kmedias).** *Asignar.* Con los centros fijos, $J=\sum_i\|x_i-c_{\pi(i)}\|^2$ y cada sumando es mínimo cuando $\pi(i)$ es el centro más cercano; mover una ciudad a un centro más cercano no puede subir su término, y si lo hace a uno estrictamente más cercano, lo baja. *Recalcular.* Con los grupos fijos, para cualquier punto $c$, por Huygens aplicado al grupo $C_h$ (con $c$ en lugar del centro global), $\sum_{i\in C_h}\|x_i-c\|^2=\sum_{i\in C_h}\|x_i-g_h\|^2+n_h\|g_h-c\|^2\ge\sum_{i\in C_h}\|x_i-g_h\|^2$, con igualdad solo si $c=g_h$: el centro de gravedad es el mejor centro posible, y reemplazarlo no sube $J$. Así $J$ no sube en ningún paso. Si en un paso de asignar cambia algún grupo, alguna ciudad pasa a un centro estrictamente más cercano y $J$ baja; entonces no se repite ninguna partición. Como hay un número finito de particiones, el algoritmo termina, y en la última vuelta no cambió ninguna asignación: ese es el punto fijo. $\blacksquare$

∎

El teorema **no** dice que el punto fijo sea el mínimo global: es un mínimo local, y depende de dónde se empiece. Con $k=3$, 300 arranques (semillas 1 a 300) terminan en 69 valores distintos de $W$: el menor es $452{,}31$ (siete veces; la primera, con la semilla 42), la mediana $456{,}34$ y el peor $701{,}00$ (semilla 84: un grupo de 5 ciudades y otro de 33). El mejor de los 300 es **mejor** que Ward ($452{,}57$), que fusiona sin deshacer. Con $k=4$ el mejor baja a $377{,}74$ (semilla 105), contra $398{,}29$ de Ward, y es una partición distinta, sin el grupo de las tres metrópolis. Por eso se corren varios arranques y se elige el de menor $W$, con centros iniciales dispersos (*k-means++*). Las versiones de producción y alternativas como t-SNE y UMAP (*uniform manifold approximation and projection*) están en [Aprendizaje automático](https://aaramirez.github.io/aprendizaje-estadistico/09-no-supervisado.html).

> **Laboratorio interactivo: k-medias paso a paso: asigna, recalcula los centros y repite; cambia la semilla inicial y mira que puede terminar en otra partición**
>
> Los centros iniciales son $k$ ciudades elegidas con la semilla. Pulsas «Asignar» y «Recalcular» una y otra vez (o «Correr hasta el final») y ves la suma de cuadrados bajar en cada paso, con la referencia de Ward y del mejor de 300 arranques. Antes de correr con una semilla nueva, apuesta si la partición final será la misma que la anterior. ¿Qué pasa con $k=3$ y las semillas 84 y 42? ¿Cambia el número de pasos con $k$?
>
> Los centros iniciales son k ciudades elegidas con la semilla. «Asignar» manda cada ciudad al centro más cercano y «Recalcular» mueve cada centro al promedio de su grupo; la suma de cuadrados no puede subir en ninguno de los dos pasos. Con k = 3, prueba las semillas 84 y 42, y también la 2026: no todas terminan en la misma partición. Los grupos se calculan con los 15 indicadores; el plano es solo la vista.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/09-conglomerados.html#09-lab-4

**La consolidación de la jerarquía.** La jerarquía da una partición razonable y sin azar, y k-medias la **afina**: se corta el dendrograma en $k$ grupos, se toman sus centros de gravedad como centros iniciales y se corre k-medias. Con $k=3$ la partición de Ward ya es un punto fijo: ninguna ciudad cambia y $W$ sigue en $452{,}57$. Con $k=4$, Ward da $398{,}29$ y la consolidación lo baja a $384{,}25$ en tres pasos, moviendo cuatro ciudades: Río Seco, Bellavista y San Andrés del Valle pasan del grupo de 24 al de 14, y Sauces pasa al grupo de las tres metrópolis, que queda en cuatro. Es lo que hace `HCPC` de FactoMineR: ACP, Ward sobre los ejes retenidos y consolidación con k-medias.

*Diagrama: **Consolidación.** Ward en $k$ grupos, sus centros, k-medias desde ellos y la partición consolidada. Con $k=3$, de $452{,}57$ a $452{,}57$ (0 ciudades cambian); con $k=4$, de $398{,}29$ a $384{,}25$ (4 ciudades cambian), contra $377{,}74$ del mejor de 300 arranques aleatorios.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/09-conglomerados.html#09-diagrama-10))

### Práctica (en la terminal): Con `scipy.cluster.hierarchy.linkage(method='ward')` y `sklearn.cluster.KMeans`, agrupa las ciudades y verifica el teorema de Huygens sumando las inercias

Vas a cortar la jerarquía de Ward en $k=2,\dots,7$ grupos, calcular $W$ y $B$ para comprobar [(9.4)](https://aaramirez.github.io/mate-multivariante/09-conglomerados.html#eq:mv09-tbw), ver que cada unión cuesta $h^2/2$ y comparar con k-medias y con la consolidación. Trabaja en la carpeta `multivariante` del [cap. 1](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html), con el entorno activado; si llegas directo, crea la carpeta y el entorno como dice el cap. 1 y descarga `ciudades.py`:

```
# Windows
cd $HOME\multivariante
.venv\Scripts\activate
curl.exe -O https://aaramirez.github.io/mate-multivariante/datos/ciudades.py

# macOS y Linux
cd ~/multivariante
source .venv/bin/activate
curl -O https://aaramirez.github.io/mate-multivariante/datos/ciudades.py
```

1. Guarda este programa como `conglomerados.py` en la carpeta.

```
"""Conglomerados de las 60 ciudades: Ward, teorema de Huygens y k-medias.
Uso: python conglomerados.py   (en la carpeta multivariante, con el entorno activado; escribe conglomerados.png)"""
import matplotlib.pyplot as plt
import numpy as np
from scipy.cluster.hierarchy import dendrogram, fcluster, linkage
from sklearn.cluster import KMeans

from ciudades import ciudades, indicadores

df = ciudades()
X = df[indicadores()].to_numpy(float)
Z = (X - X.mean(axis=0)) / X.std(axis=0)  # media 0 y desviación con 1/n: cada columna suma 60 de cuadrados
n, p = Z.shape
T = (Z**2).sum()
print(f"inercia total T = {T:.2f}  (n p = {n * p})")

# 1. Jerarquía de Ward y cortes de k = 2 a 7
L = linkage(Z, method="ward")
print("\nalturas de las últimas 5 uniones:", np.round(L[-5:, 2], 2))
print("\n k  tamaños             dentro W   entre B   B + W    R2")
W_ward = []
for k in range(2, 8):
    etiqueta = fcluster(L, k, criterion="maxclust")
    grupos = [Z[etiqueta == g] for g in np.unique(etiqueta)]
    W = sum(((a - a.mean(axis=0)) ** 2).sum() for a in grupos)
    B = sum(len(a) * (a.mean(axis=0) ** 2).sum() for a in grupos)  # el centro global es 0
    W_ward.append(W)
    tam = sorted((len(a) for a in grupos), reverse=True)
    print(f"{k:2d}  {str(tam):<18} {W:9.2f} {B:9.2f} {B + W:8.2f}  {B / T:.3f}")

# 2. El costo de cada fusión es la inercia que se pierde: h^2 / 2
print("\nunión a altura h  ->  h^2 / 2:", [(round(float(h), 2), round(float(h) ** 2 / 2, 2)) for h in L[-3:, 2]])

# 3. k-medias con 10 arranques y la semilla del curso
print("\n k  tamaños k-medias   W k-medias   W Ward")
W_km = []
for k in range(2, 8):
    km = KMeans(n_clusters=k, n_init=10, random_state=2026).fit(Z)
    W_km.append(km.inertia_)
    tam = sorted((int(t) for t in np.bincount(km.labels_)), reverse=True)
    print(f"{k:2d}  {str(tam):<18} {km.inertia_:10.2f}  {W_ward[k - 2]:8.2f}")

# 4. Consolidación: los centros de Ward como arranque de k-medias
for k in (3, 4):
    etiqueta = fcluster(L, k, criterion="maxclust")
    centros = np.array([Z[etiqueta == g].mean(axis=0) for g in np.unique(etiqueta)])
    km = KMeans(n_clusters=k, init=centros, n_init=1).fit(Z)
    cambian = int((km.labels_ != etiqueta - 1).sum())
    ward_w = sum(((Z[etiqueta == g] - Z[etiqueta == g].mean(axis=0)) ** 2).sum() for g in np.unique(etiqueta))
    print(f"\nk = {k}: Ward {ward_w:.2f} -> Ward + k-medias {km.inertia_:.2f}; "
          f"ciudades que cambian de grupo: {cambian}")

# 5. Figura: dendrograma con el corte en 3 y W contra k
fig, ejes = plt.subplots(1, 2, figsize=(12, 4.2))
corte = (L[-2, 2] + L[-3, 2]) / 2
dendrogram(L, ax=ejes[0], no_labels=True, color_threshold=corte)
ejes[0].axhline(corte, color="k", ls="--", lw=1)
ejes[0].set_title("Ward sobre las 60 ciudades, corte en 3 grupos")
ejes[0].set_ylabel("altura de la unión")
ks = range(2, 8)
ejes[1].plot(ks, W_ward, "o-", label="Ward")
ejes[1].plot(ks, W_km, "s--", label="k-medias (10 arranques)")
ejes[1].set_xlabel("k")
ejes[1].set_ylabel("inercia dentro W (T = 900)")
ejes[1].legend()
plt.tight_layout()
plt.savefig("conglomerados.png", dpi=120)
plt.show()
```

2. Ejecútalo:

```
python conglomerados.py
```

**Qué observar:** que $B+W$ da $900{,}00$ en todas las filas (Huygens) mientras $W$ baja al subir $k$: $606{,}51$; $452{,}57$; $398{,}29$; $347{,}54$; $303{,}73$ y $262{,}15$ ($R^2=0{,}326$ con $k=2$ y $0{,}497$ con $k=3$). Que las alturas $10{,}42$; $17{,}55$ y $24{,}23$ valen $h^2/2=54{,}28$; $153{,}94$ y $293{,}49$, lo que $W$ baja entre cortes consecutivos. Que k-medias con 10 arranques da igual o menos inercia que Ward ($452{,}49$ contra $452{,}57$ con $k=3$; $378{,}82$ contra $398{,}29$ con $k=4$). Y que en la consolidación con $k=3$ no cambia ninguna ciudad y con $k=4$ cambian 4 ($W$ de $398{,}29$ a $384{,}25$). Si `plt.show()` no abre ventana, mira `conglomerados.png`.

> **En la práctica.** **Dónde vive agrupar.** La segmentación de clientes de un banco o de una tienda en línea agrupa personas por su comportamiento, casi siempre con k-medias, y se interpreta con el perfil de cada grupo. En genética se agrupan muestras con jerarquías y mapas de calor; en ecología, sitios por las especies que tienen, con Jaccard; en compresión de imágenes, k-medias reduce los colores a una paleta de $k$. En R, `hclust`, `kmeans`, `cluster::daisy` (Gower) y `FactoMineR::HCPC` (ACP, jerarquía y consolidación); en Python, `scipy.cluster.hierarchy` y `scikit-learn` (`KMeans`, `AgglomerativeClustering`).

## Ejercicios

**Ejercicio 9.1** ★☆☆. Seis ciudades tienen, en un indicador, los valores $2,\,4,\,6,\,14,\,16,\,18$, repartidos en $\{2,4,6\}$ y $\{14,16,18\}$. Calcula $T$, $W$, $B$ y $R^2$ y comprueba que $T=B+W$.

**Pista.** El centro global es la media de los seis valores; los de los grupos son $4$ y $16$.

**Solución.** La media global es $10$ y $T=64+36+16+16+36+64=232$. Dentro: $W=(4+0+4)+(4+0+4)=16$. Entre: $B=3(4-10)^2+3(16-10)^2=108+108=216$. Suman $232$ y $R^2=216/232\approx0{,}931$.

**Ejercicio 9.2** ★☆☆. Calcula $\Delta I$ de [(9.5)](https://aaramirez.github.io/mate-multivariante/09-conglomerados.html#eq:mv09-ward) al unir un grupo de 12 ciudades con uno de 4 cuyos centros están a distancia 3. ¿Qué une Ward antes: ese par, dos grupos de 20 a distancia 3 o dos de 2 a distancia 5?

**Pista.** Usa $\frac{n_an_{a'}}{n_a+n_{a'}}d^2$ en cada caso y elige el menor costo.

**Solución.** Con $12$ y $4$: $\frac{12\cdot4}{16}\cdot9=27$. Con dos de $20$: $\frac{400}{40}\cdot9=90$. Con dos de $2$ a distancia $5$: $\frac44\cdot25=25$. Ward une primero los de 2 ($25$), luego los de 12 y 4 ($27$) y al final los grandes ($90$), aunque estén más cerca.

**Ejercicio 9.3** ★★☆. La unión de 3 a 2 grupos de Ward junta uno de 24 ciudades y otro de 19, y $W$ pasa de $452{,}57$ a $606{,}51$. Calcula $\Delta I$, la altura $h$ y la distancia entre los centros.

**Pista.** $\Delta I$ es la diferencia de las dos inercias; $h=\sqrt{2\Delta I}$; despeja $d^2$ de [(9.5)](https://aaramirez.github.io/mate-multivariante/09-conglomerados.html#eq:mv09-ward).

**Solución.** $\Delta I=606{,}51-452{,}57=153{,}94$ y $h=\sqrt{307{,}88}=17{,}55$. Con $\frac{24\cdot19}{43}=10{,}605$, $d^2=153{,}94/10{,}605=14{,}52$ y $d=3{,}81$ (unidades de $Z$).

**Ejercicio 9.4** ★★☆. Comprueba que la fórmula de Lance-Williams [(9.3)](https://aaramirez.github.io/mate-multivariante/09-conglomerados.html#eq:mv09-lw) da el mínimo para el enlace simple y el máximo para el completo, y que da la media ponderada para el promedio.

**Pista.** Usa $\min\{a,b\}=\frac{a+b}2-\frac{|a-b|}2$ y $\max\{a,b\}=\frac{a+b}2+\frac{|a-b|}2$.

**Solución.** Con $\alpha_a=\alpha_b=\frac12$, $\beta=0$ y $\gamma=-\frac12$, [(9.3)](https://aaramirez.github.io/mate-multivariante/09-conglomerados.html#eq:mv09-lw) queda $\frac{\delta(K,A)+\delta(K,B)}2-\frac{|\delta(K,A)-\delta(K,B)|}2=\min$; con $\gamma=+\frac12$, el $\max$. Para el promedio, la media de todos los pares entre $K$ y $A\cup B$ es la de los pares con $A$ (peso $n_a$) y los pares con $B$ (peso $n_b$): $\frac{n_a\delta(K,A)+n_b\delta(K,B)}{n_a+n_b}$, o sea $\alpha_a=\frac{n_a}{n_a+n_b}$, $\alpha_b=\frac{n_b}{n_a+n_b}$ y $\beta=\gamma=0$.

**Ejercicio 9.5** ★★★. Demuestra que al pasar una ciudad $x$ del grupo $A$ (tamaño $n_a\ge2$, centro $g_a$) al grupo $A'$ (tamaño $n_{a'}$, centro $g_{a'}$), la inercia dentro cambia en

$$
\Delta W=\frac{n_{a'}}{n_{a'}+1}\,\|x-g_{a'}\|^2-\frac{n_a}{n_a-1}\,\|x-g_a\|^2 .
$$

Con las ciudades de $k=3$, mover La Capital (grupo de 17, a $\|x-g_a\|^2=29{,}758$ de su centro) al grupo de 24 (a $110{,}789$): ¿cuánto cambia $W$?

**Pista.** Una ciudad sola es un grupo de inercia 0: usa el teorema de Ward con $A=\{x\}$ para el grupo que la recibe, y de nuevo para el que la pierde.

**Solución.** Unir $\{x\}$ (un punto, de inercia 0) con $A'$ es el caso $n_a=1$ del teorema [Teorema 9.8](https://aaramirez.github.io/mate-multivariante/09-conglomerados.html#mv09-ward): $I(A'\cup\{x\})-I(A')=\frac{n_{a'}}{n_{a'}+1}\|x-g_{a'}\|^2$. Para el grupo que pierde a $x$, sea $g'$ el centro de $A\setminus\{x\}$; por el mismo teorema, $I(A)-I(A\setminus\{x\})=\frac{n_a-1}{n_a}\|x-g'\|^2$. Como $g_a=\frac{(n_a-1)g'+x}{n_a}$, resulta $x-g_a=\frac{n_a-1}{n_a}(x-g')$, o sea $\|x-g'\|^2=\bigl(\frac{n_a}{n_a-1}\bigr)^2\|x-g_a\|^2$, y la baja es $\frac{n_a}{n_a-1}\|x-g_a\|^2$. La resta da la fórmula. Con La Capital: $\Delta W=\frac{24}{25}\cdot110{,}789-\frac{17}{16}\cdot29{,}758=106{,}357-31{,}617=74{,}74$, y en efecto $W$ pasa de $452{,}57$ a $527{,}31$.

**Ejercicio 9.6** ★★★. Cuatro puntos son los vértices de un rectángulo: $(0,0),(0,1),(3,0),(3,1)$. Muestra que la partición en «arriba» y «abajo» es un punto fijo de k-medias con $k=2$ y que la partición en «izquierda» y «derecha» tiene una inercia dentro mucho menor. ¿Qué enseña esto sobre el teorema de k-medias?

**Pista.** Calcula los centros de «arriba» y «abajo» y mira a cuál centro queda más cerca cada punto.

**Solución.** Los centros de «arriba» y «abajo» son $(1{,}5;\,1)$ y $(1{,}5;\,0)$. El punto $(0,1)$ está a $2{,}25$ del suyo y a $3{,}25$ del otro, y lo mismo pasa con los demás: es un punto fijo, con $W=4\cdot2{,}25=9$. Con «izquierda» y «derecha», los centros son $(0;\,0{,}5)$ y $(3;\,0{,}5)$ y $W=4\cdot0{,}25=1$. Con $T=10$, $R^2$ es $0{,}1$ y $0{,}9$. El teorema garantiza que k-medias termina, no que termine en el mejor.

**Ejercicio 9.7** ★★☆. Con los tres grupos de Ward, define para cada indicador $\eta_j^2=B_j/60$, con $B_j$ la inercia entre grupos de la columna $j$ de $Z$ (inercia total 60). Calcúlala con `ciudades.py` y comprueba que el promedio de los 15 es $R^2=0{,}497$. ¿Qué indicador separa mejor los grupos y cuál casi no los separa?

**Pista.** La inercia total de $Z$ es la suma de las de sus 15 columnas, y lo mismo $B$ y $W$ (por Huygens, columna por columna).

**Solución.** Como $T=\sum_jT_j$ y $B=\sum_jB_j$ con $T_j=60$, $R^2=\frac1{15}\sum_j\eta_j^2$. Salen sol $0{,}708$, temperatura $0{,}680$, canasta $0{,}634$, lluvia $0{,}590$, ingreso $0{,}582$, …, viaje $0{,}247$ y ciclovía $0{,}042$; el promedio es $0{,}497$. El sol separa mejor; la ciclovía casi no, porque su peso estaba en el tercer eje del ACP (movilidad), que los grupos no usan.

## Con la IA

### Prompt para la IA: Revisa mi análisis de conglomerados

```
Te paso mi tabla (qué es cada fila y cada columna, con sus escalas de medida) y los grupos que obtuve. Revisa, en este orden: si la distancia es adecuada para el tipo de variables (estandarizadas, binarias, mixtas con Gower); qué forma de grupos favorece el método que usé (Ward: redondos y parecidos; simple: cadenas; completo: compactos) y qué hace con los atípicos; cómo elegí $k$ (el salto entre alturas, no solo $W$); si con k-medias probé varios arranques; y cuánta inercia explican los grupos, $R^2=B/T$. Dime cómo probar si son estables y qué no puedo concluir.
```

## La idea clave

Agrupar es repartir la inercia: $T=B+W$ por Huygens, y todo método busca grupos con mucha $B$ y poca $W$. Una **partición** reparte las ciudades; una **jerarquía** da todas las particiones anidadas, con una altura por unión. La distancia se elige primero (euclídea sobre $Z$, Jaccard para binarios, Gower para mixtos) y agrupar con $q<p$ ejes solo encoge las distancias. Los enlaces simple, completo y promedio se actualizan con Lance-Williams, y el simple encadena. **Ward** une el par con menor $\Delta I=\frac{n_an_{a'}}{n_a+n_{a'}}\|g_a-g_{a'}\|^2$. **k-medias** baja $W$ en cada paso y termina, pero en un mínimo local; consolidar la jerarquía con k-medias la afina. Con las 60 ciudades: tres grupos de 24, 19 y 17 con $R^2=0{,}497$, y con cuatro, las tres metrópolis aparte.

*Agrupar es repartir la inercia: lo que se gana entre grupos se pierde dentro, y Ward elige la fusión que menos pierde.*

## Pruébate

### Pruébate

- **¿En qué se distingue una partición de una jerarquía?**
  Respuesta: La jerarquía es una sucesión de $n$ particiones anidadas, cada una por unión de dos grupos de la anterior, con una altura por unión.
- **¿Por qué Jaccard y no la concordancia simple si «no tiene» no informa?**
  Respuesta: La concordancia cuenta los dobles ceros como parecido; Jaccard los ignora.
- **¿Por qué agrupar en el plano puede dar otros grupos que con todos los indicadores?**
  Respuesta: Con $q$ ejes las distancias solo se encogen, y lo descartado puede ser estructura.
- **¿Qué es el efecto cadena?**
  Respuesta: Que el enlace simple junta dos nubes lejanas si hay una cadena de puntos cercanos entre ellas.
- **¿Qué enuncia Huygens y por qué no se elige $k$ con el $W$ más bajo?**
  Respuesta: $T=B+W$ para toda partición; $W$ baja siempre al refinar, y $k$ se elige donde bajar un grupo más deja de pagar.
- **¿Qué cuesta la unión de Ward?**
  Respuesta: $\frac{n_an_{a'}}{n_a+n_{a'}}\|g_a-g_{a'}\|^2$, la inercia entre que se pierde.
- **¿Termina k-medias? ¿Llega al mínimo global?**
  Respuesta: Termina siempre, pero en un mínimo local que depende de los centros iniciales.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Cómo se elige $k$ con la silueta, la estadística de brecha (*gap statistic*) o el criterio de Calinski y Harabasz, y qué relación tienen con $B$ y $W$?
   Pista: busca «silhouette gap statistic Calinski-Harabasz number of clusters».
2. ¿Qué hace k-means++ al elegir los centros iniciales y qué garantiza sobre la inercia?
   Pista: busca «k-means++ Arthur Vassilvitskii».
3. ¿Qué son el enlace por centroide y por mediana, y por qué su dendrograma puede tener inversiones?
   Pista: busca «centroid linkage inversions dendrogram».
4. ¿Cómo agrupa DBSCAN (*density-based spatial clustering of applications with noise*), y qué grupos encuentra que Ward y k-medias no encuentran?
   Pista: busca «DBSCAN density-based clustering».
5. ¿Cómo se mide la estabilidad de unos grupos con remuestreo (*bootstrap*)?
   Pista: busca «clusterwise stability bootstrap Hennig».

## Para saber más

### Para saber más

- [Hierarchical clustering](https://en.wikipedia.org/wiki/Hierarchical_clustering) · la clasificación ascendente y descendente, los enlaces y la fórmula de Lance-Williams, en inglés
- [Ward's method](https://en.wikipedia.org/wiki/Ward%27s_method) · el criterio de Ward y su costo, en inglés
- [k-means clustering](https://en.wikipedia.org/wiki/K-means_clustering) · el algoritmo de Lloyd, sus mínimos locales y variantes, en inglés
- [Gower's distance](https://en.wikipedia.org/wiki/Gower%27s_distance) · el coeficiente de Gower para datos mixtos, en inglés
- [scipy.cluster.hierarchy.linkage](https://docs.scipy.org/doc/scipy/reference/generated/scipy.cluster.hierarchy.linkage.html) · la jerarquía de la práctica, con los métodos y la matriz de uniones
- [sklearn.cluster.KMeans](https://scikit-learn.org/stable/modules/generated/sklearn.cluster.KMeans.html) · k-medias en scikit-learn, con n_init e init
- [FactoMineR: Multivariate Exploratory Data Analysis and Data Mining](https://cran.r-project.org/package=FactoMineR) · el paquete de R con la función HCPC (ACP, jerarquía y consolidación)
- [Aprendizaje automático: aprendizaje no supervisado](https://aaramirez.github.io/aprendizaje-estadistico/09-no-supervisado.html) · k-medias de producción, t-SNE y UMAP
