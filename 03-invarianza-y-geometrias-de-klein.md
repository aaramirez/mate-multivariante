---
titulo: "Grupos de transformaciones y geometrías de Klein en estadística"
curso: "Análisis multivariante"
posicion: "Capítulo 03 de 11"
url: https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Grupos de transformaciones y geometrías de Klein en estadística

*En la tabla de quince indicadores, La Capital y Puerto Alba están a una distancia euclídea de 1 480,8. Si la temperatura se escribe en °F y el ingreso en miles de pesos, la misma pareja queda a 991,3; si los indicadores se mezclan con una matriz invertible cualquiera, a 6 840,0. La distancia de Mahalanobis vale 7,0986 en los tres casos. Este capítulo explica por qué: una cantidad estadística tiene sentido solo ante las transformaciones que deja pasar, y esas transformaciones forman un grupo. Con acciones de grupos, órbitas y estabilizadores, el programa de Erlangen de Klein, la fórmula $A\Sigma A^\top$ y las demostraciones de qué se conserva al centrar, reducir y rotar, se ve por qué la métrica de Mahalanobis es la del grupo afín y por qué el análisis de componentes principales de covarianzas y el de correlaciones responden preguntas distintas.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html.

El material de Matemática está en proceso de curado: puede tener errores.

En el [cap. 1](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html) la tabla de las sesenta ciudades se midió con cuatro distancias y el resultado dependía de la elegida: el vecino más cercano de La Capital cambiaba según se usara la distancia bruta, la estandarizada o la de Mahalanobis. En el [cap. 2](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html) el análisis general dejó la métrica $M$ y los pesos $D$ como parámetros libres. Falta el criterio para elegir, y este capítulo lo da: **lo que cambia al cambiar de unidades o de ejes no es un dato de las ciudades, es un artefacto de cómo se escribió la tabla**. Un método serio debe dar la misma respuesta ante todo cambio de escritura que no cambie lo medido, y el conjunto de esos cambios es un grupo. Los grupos y sus acciones se estudian en [Álgebra](https://aaramirez.github.io/mate-algebra/01-grupos.html); aquí se usa lo mínimo.

**Observación 3.1** (Los datos de este capítulo). Todo es ficticio, como se dijo en el cap. 1. Se usan dos nubes. La primera es la tabla $X$ de 60 ciudades por 15 indicadores, con las convenciones del curso: medias y covarianza $\Sigma$ con pesos $1/n$ ($n=60$), $Z$ la tabla centrada y reducida y $R=Z^\top Z/n$ la matriz de correlaciones. La segunda es una nube plana de dos indicadores estandarizados, la de **ingreso** y **alquiler** (correlación $0{,}858$), o la de **temperatura** y **mortalidad infantil** ($0{,}530$), que se ve a simple vista. Cuando aparezcan dos ciudades en la nube plana serán Tres Ríos y Valle Sereno; en los quince indicadores, La Capital y Puerto Alba. Las cifras salen de `ciudades.py`.

## Acciones de grupos, órbitas y estabilizadores

> **Imagínalo así.** Una melodía tocada en do y la misma melodía tocada en re son dos partituras distintas y una sola canción. Transponer es una operación que se puede repetir y deshacer, y lo que no cambia al transponer (los intervalos entre las notas) es lo que define la canción. Las partituras que se alcanzan unas a otras transponiendo forman una familia, y esa familia es lo que en este capítulo se llama una órbita.

Un **grupo** (*group*) $G$ es un conjunto con una operación asociativa, un elemento neutro $e$ e inversos. Una **acción** (*action*) de $G$ sobre un conjunto $E$ asigna a cada $g\in G$ una biyección $x\mapsto g\cdot x$ de $E$ en sí mismo con $e\cdot x=x$ y $(gh)\cdot x=g\cdot(h\cdot x)$. De cada punto $x\in E$ se definen dos conjuntos:

- su **órbita** (*orbit*), $G\cdot x=\{g\cdot x: g\in G\}$, todos los puntos a los que $G$ puede llevar a $x$;
- su **estabilizador** (*stabilizer*), $G_x=\{g\in G: g\cdot x=x\}$, las transformaciones que dejan a $x$ quieto.

**Proposición 3.2** (las órbitas parten el conjunto). La relación $x\sim y$ si $y=g\cdot x$ para algún $g\in G$ es de equivalencia, y sus clases son las órbitas. En consecuencia, $E$ es la unión disjunta de las órbitas.

**Demostración · [Proposición 3.2](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html#mv03-orbitas).** Es reflexiva, porque $x=e\cdot x$. Es simétrica: si $y=g\cdot x$, entonces $g^{-1}\cdot y=g^{-1}\cdot(g\cdot x)=(g^{-1}g)\cdot x=x$. Es transitiva: si $y=g\cdot x$ y $z=h\cdot y$, entonces $z=(hg)\cdot x$. La clase de $x$ es $\{y: y\sim x\}=G\cdot x$. Dos clases de equivalencia o son iguales o son disjuntas. $\blacksquare$

∎

**Teorema 3.3** (órbita y estabilizador). Si $G$ es finito, para todo $x\in E$ se cumple $|G|=|G\cdot x|\cdot|G_x|$.

**Demostración · [Teorema 3.3](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html#mv03-orbita-estab).** La idea: la aplicación $g\mapsto g\cdot x$ cubre la órbita, y las veces que cubre cada punto son siempre las mismas. Es sobreyectiva por definición de órbita. Además, $g\cdot x=h\cdot x$ equivale a $h^{-1}g\cdot x=x$, es decir, a $h^{-1}g\in G_x$, o a $g\in hG_x$. Así, la preimagen de $h\cdot x$ es la clase lateral $hG_x$, que tiene $|G_x|$ elementos para todo punto de la órbita. $|G|$ es la suma, sobre los puntos de la órbita, de $|G_x|$. $\blacksquare$

∎

Dos ejemplos finitos caben en una figura. Las ocho simetrías de un cuadrado actúan sobre sus cuatro vértices: la órbita del vértice 1 es todo el cuadrado y su estabilizador tiene dos elementos, la identidad y la reflexión por su diagonal; $8=4\cdot2$. Las seis permutaciones de tres coordenadas actúan sobre vectores de $\mathbb R^3$: el vector $(1,2,3)$ tiene una órbita de seis vectores y estabilizador trivial, el $(1,1,3)$ una de tres y estabilizador de dos, y el $(2,2,2)$ una de uno y estabilizador de seis. Cuantas más coordenadas repetidas, más simetría y menos órbita.

*Diagrama: **Tres acciones de grupos.** Las simetrías del cuadrado sobre sus vértices ($8=4\cdot2$), las permutaciones de las coordenadas sobre vectores de $\mathbb R^3$ (con órbitas de 6, 3 y 1) y las rotaciones del plano, cuyas órbitas son las circunferencias centradas en el origen.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html#03-diagrama-1))

En estadística, el grupo que importa actúa sobre las tablas. El **grupo afín** (*affine group*) $\operatorname{Aff}(p)$ de $\mathbb R^p$ son las transformaciones $x\mapsto Ax+b$ con $A$ invertible de $p\times p$ y $b\in\mathbb R^p$. Actúa sobre las tablas de $n$ individuos por $p$ variables (filas $x_i^\top$) así:

$$
(A,b)\cdot X=XA^\top+\mathbf 1b^\top ,\tag{3.1}
$$

que es lo que ocurre cuando se vuelven a medir las variables en otras unidades, con otros orígenes o combinando unas con otras. Es una acción: la identidad no cambia nada, y aplicar $(A,b)$ y luego $(A',b')$ es aplicar $(A'A,A'b+b')$. La órbita de una tabla $X$ es la familia de **todas las maneras de escribir la misma nube**. Lo que sorprende es qué punto de qué espacio es una órbita.

**Proposición 3.4** (la órbita afín es un subespacio de Rⁿ). Sea $Y=(I-\frac1n\mathbf 1\mathbf 1^\top)X$ la tabla centrada, de rango $p$ (columnas linealmente independientes). Otra tabla $X'$, de rango $p$ tras centrarla, está en la órbita afín de $X$ si y solo si las columnas de $Y$ y de $Y'$ generan el mismo subespacio de $\mathbb R^n$. Por tanto, las órbitas afines de nubes con $n$ puntos y $p$ variables corresponden a los subespacios de dimensión $p$ contenidos en $\mathbf 1^\perp\subset\mathbb R^n$.

**Demostración · [Proposición 3.4](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html#mv03-orbita-afin).** Centrar anula $\mathbf 1b^\top$ y deja $Y'=YA^\top$ si $X'=XA^\top+\mathbf 1b^\top$. Entonces las columnas de $Y'$ son combinaciones de las de $Y$ y, como $A$ es invertible, generan lo mismo. Recíprocamente, si $\operatorname{col}(Y')=\operatorname{col}(Y)$, cada columna de $Y'$ es combinación lineal de las de $Y$, o sea $Y'=YB$ para una matriz $B$ de $p\times p$; por rango, $B$ es invertible. Con $A^\top=B$ y $b=\bar x'-A\bar x$ (las medias), $X'=XA^\top+\mathbf 1b^\top$. $\blacksquare$

∎

**Corolario 3.5**. Sea $H=Y(Y^\top Y)^{-1}Y^\top$ la matriz de proyección sobre $\operatorname{col}(Y)$, con entradas $h_{ij}$. La distancia de Mahalanobis entre los individuos $i$ y $j$ (con $S=Y^\top Y/n$) cumple $d_M^2(i,j)=n\,(h_{ii}+h_{jj}-2h_{ij})$. En particular **solo depende de la órbita** de la nube.

**Demostración · [Corolario 3.5](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html#mv03-sombrero).** Con $y_i^\top$ la fila $i$ de $Y$, $h_{ij}=y_i^\top(Y^\top Y)^{-1}y_j$. Entonces $d_M^2(i,j)=(y_i-y_j)^\top S^{-1}(y_i-y_j)=n\,(y_i-y_j)^\top(Y^\top Y)^{-1}(y_i-y_j)$, y al desarrollar el producto salen $h_{ii}+h_{jj}-2h_{ij}$. $H$ depende solo del subespacio $\operatorname{col}(Y)$ y no de la base que lo genera. $\blacksquare$

∎

Con las ciudades, $H$ es de $60\times60$ y de traza $15$, y el mayor $h_{ii}$ es el de La Capital, $0{,}660$. La distancia entre La Capital y Puerto Alba sale así: $d_M^2=50{,}39$ y $d_M=7{,}0986$. Conviene guardar el enfoque: la **forma** de una nube salvo cambio de escritura es un subespacio de $\mathbb R^n$, un punto de una variedad de Grassmann; el [cap. 5](https://aaramirez.github.io/mate-multivariante/05-componentes-multidimensionales.html) la estudia para subespacios de $\mathbb R^p$.

## El programa de Erlangen: una geometría es lo que un grupo deja invariante

> **Imagínalo así.** Un plano de metro y un mapa a escala de la ciudad no se parecen en las distancias, pero sí en qué estación sigue a cuál. El plano admite deformar distancias y curvas mientras se conserven el orden y las conexiones; el mapa admite solo agrandar o reducir todo por igual y conserva las razones entre distancias. Cambia el conjunto de deformaciones permitidas, y con él, lo que cuenta.

En 1872, Felix Klein, al asumir una cátedra en Erlangen, propuso ordenar las geometrías de su época con una sola idea: una **geometría** (*geometry*) es un espacio $E$ junto con un grupo $G$ que actúa sobre él, y estudia las propiedades de las figuras que $G$ no cambia. La geometría euclídea es la del grupo de movimientos rígidos; la afín, la del grupo afín; la proyectiva, la de las transformaciones proyectivas. Cuanto más grande el grupo, menos propiedades sobreviven, y las que quedan valen para más figuras (la inclusión de grupos invierte la inclusión de geometrías). Las isometrías (*isometries*), la geometría euclídea y la afín se tratan en [Geometría](https://aaramirez.github.io/mate-geometria/10-geometria-afin.html).

**Definición 3.6** (invariante y equivariante). Sea $G$ un grupo que actúa sobre $E$. Una función $f:E\to F$ es **invariante** (*invariant*) si $f(g\cdot x)=f(x)$ para todo $g$ y $x$; es constante en las órbitas. Es **equivariante** (*equivariant*) si $f(g\cdot x)=g\cdot f(x)$, donde $G$ actúa también sobre $F$: se mueve con el objeto.

En estadística: la **media** de una nube es equivariante ante el grupo afín ($g(AX+b)=Ag+b$); la **varianza** de una variable es invariante ante traslaciones y no lo es ante cambios de escala; la distancia de Mahalanobis es invariante ante todo el grupo afín. La tabla de la figura siguiente ordena los grupos del capítulo: uno dentro de otro, con lo que cada uno conserva.

*Diagrama: **Los grupos de transformaciones de una nube.** Cada grupo contiene al de abajo: las traslaciones están en las isometrías y en las escalas por variable; las isometrías, en las similitudes (*similarities*: isometrías más un cambio de tamaño); las similitudes y las escalas por variable, en el grupo afín. A cada grupo le corresponde lo que conserva y los métodos que respetan esa invarianza.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html#03-diagrama-2))

El grupo afín tiene además una propiedad estadística notable. Una métrica es una elección de producto interno, y el grupo afín cambia de métrica al cambiar de coordenadas. Para fijar ideas, escribir el mismo producto interno en las coordenadas nuevas $x'=Ax$ exige cambiar su matriz $M$ por $A^{-\top}MA^{-1}$.

**Proposición 3.7** (el espacio de las métricas es GL(p)/O(p)). El grupo $GL(p)$ actúa sobre las matrices simétricas definidas positivas de $p\times p$ por $A\cdot M=A^{-\top}MA^{-1}$. La acción es transitiva (hay una sola órbita) y el estabilizador de la identidad es el grupo ortogonal $O(p)=\{Q: Q^\top Q=I\}$. Así, el conjunto de las métricas se identifica con el cociente $GL(p)/O(p)$, de dimensión $p^2-\frac{p(p-1)}2=\frac{p(p+1)}2$.

**Demostración · [Proposición 3.7](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html#mv03-metricas).** Es una acción: $(AB)\cdot M=(AB)^{-\top}M(AB)^{-1}=A^{-\top}(B^{-\top}MB^{-1})A^{-1}$. Es transitiva: toda $M$ simétrica definida positiva se factoriza como $M=C^\top C$ con $C$ invertible (factorización de Cholesky, *Cholesky decomposition*, o raíz cuadrada); con $A=C^{-1}$ se tiene $A\cdot I=A^{-\top}A^{-1}=C^\top C=M$. El estabilizador de $I$ es el de las $A$ con $A^{-\top}A^{-1}=I$, o sea $(A A^\top)^{-1}=I$, es decir $AA^\top=I$: las matrices ortogonales. La dimensión sale de $\dim GL(p)=p^2$ y $\dim O(p)=p(p-1)/2$. $\blacksquare$

∎

Para $p=15$ hay $120$ dimensiones de métricas posibles, y la del cap. 2 era un punto cualquiera. El grupo afín **no distingue** entre métricas: lleva cualquiera a cualquiera. Una métrica buena debe deducirse de la propia nube, y la candidata natural es $\Sigma^{-1}$ (sección 5).

## Transformaciones afines y la geometría afín de una nube de datos

> **Imagínalo así.** Una fotografía de un campo de cultivo tomada en diagonal estira unas direcciones y achata otras, pero las hileras paralelas siguen siendo paralelas, los puntos medios siguen siendo puntos medios y una recta sigue siendo una recta. Esa es una transformación afín: pierde distancias y ángulos, no pierde lo alineado ni las proporciones sobre una recta.

Una **transformación afín** (*affine map*) de $\mathbb R^p$ es $x\mapsto Ax+b$ con $A$ invertible. Conserva las rectas (la imagen de una recta es una recta), el paralelismo y las razones de longitudes sobre una misma recta, y en particular los puntos medios y los baricentros. Esto último dice que **el centro de gravedad de una nube es afín**: si $g=\sum d_ix_i$ con pesos que suman 1, entonces $\sum d_i(Ax_i+b)=Ag+b$. Lo que una transformación afín no conserva son las distancias, los ángulos y las áreas (estas últimas se multiplican por $|\det A|$).

La **geometría afín de una nube** es lo que se puede decir de ella sin comprometerse con unas unidades ni unos ejes: su centro, su órbita (el subespacio de la proposición [Proposición 3.4](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html#mv03-orbita-afin)), las razones sobre rectas y las magnitudes que se construyan con esa información. Pasar la temperatura de las ciudades de °C a °F es $x\mapsto\frac95x+32$ sobre una coordenada, que es una transformación afín de $\mathbb R^{15}$ con $A$ diagonal; la geometría afín es la que no se entera.

> **Laboratorio interactivo: Aplica a la nube una traslación, una rotación, un cambio de escala o una transformación afín, y mira qué cantidades se conservan**
>
> Elige dos indicadores y compón $x\mapsto R(\theta)\,\mathrm{diag}(s_x,s_y)\,[[1,h],[0,1]]\,x+t$ con los deslizadores. Dibuja la nube original (círculos huecos) y la transformada, con la elipse de 2 desviaciones y el eje principal de cada una, y una tabla de ocho magnitudes: la media, la varianza de $x$, la distancia euclídea entre Tres Ríos y Valle Sereno, los valores propios de $\Sigma$, la razón entre dos distancias, $\lambda_1/\lambda_2$, la correlación y la distancia de Mahalanobis. Dice a qué grupo pertenece lo que hiciste. ¿Qué filas siguen en verde con la rotación sola? ¿Y con una cizalla?
>
> La transformación es x ↦ R(θ)·diag(sx, sy)·[[1, h], [0, 1]]·x + t, en unidades de desviación típica. Mueve un deslizador a la vez y mira qué filas de la tabla siguen en verde. El segmento marca a Tres Ríos y Valle Sereno; la tercera ciudad de la razón de distancias es La Capital.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html#03-lab-1

*Diagrama: **La nube de ingreso y alquiler bajo cuatro transformaciones.** Una traslación y una rotación de $40^\circ$ no cambian la distancia entre Tres Ríos y Valle Sereno ($1{,}69$); un cambio de escala ($1{,}8$ y $0{,}6$) la baja a $1{,}07$ y una cizalla (*shear*) la sube a $2{,}52$. En las cuatro, la distancia de Mahalanobis sigue valiendo $2{,}93$.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html#03-diagrama-3))

La dirección natural de la pregunta es qué hace falta para que dos nubes sean «la misma» desde el punto de vista afín. Ya está respondida: tienen el mismo subespacio de $\mathbb R^n$. Se ve mejor en una galería: tomada una nube, se le aplican matrices invertibles al azar y se mira qué magnitudes de un par de ciudades sobreviven. Esa galería es la órbita.

> **Laboratorio interactivo: La órbita de una nube bajo el grupo afín: mira todas las nubes que tienen la misma distancia de Mahalanobis**
>
> Se parte de la nube de dos indicadores y se le aplican, con la semilla que verás en la lectura, matrices $A$ invertibles al azar con el número de condición máximo que elijas. Primero apuestas qué hará la distancia de Mahalanobis entre dos ciudades al recorrer la órbita, y pulsas «Revelar». Se muestran la galería de nubes, las barras de la distancia euclídea (que baila) y la línea de la de Mahalanobis (que no se mueve). La última casilla blanquea cada nube con su propia covarianza y la gira sobre la primera: coinciden, porque todas son la misma forma. Cambia las ciudades A y B y la deformación máxima: ¿hay alguna que haga variar la distancia de Mahalanobis?
>
> Cada nube se obtiene de la original con x ↦ Ax + b, con A invertible al azar (semilla en la lectura). Elige primero una de las tres respuestas y pulsa «Revelar». En la última casilla, cada nube se blanquea con su propia covarianza y se gira lo mejor posible sobre la primera: si son la misma forma, coinciden.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html#03-lab-2

*Diagrama: **La misma pareja de ciudades en diez nubes de una órbita.** La distancia euclídea entre Tres Ríos y Valle Sereno varía de $1{,}13$ a $3{,}83$ según la matriz $A$ aplicada; la de Mahalanobis, con la covarianza de cada nube, vale $2{,}93$ en todas.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html#03-diagrama-4))

## El operador de covarianza y cómo se transforma

> **Imagínalo así.** Un mapa de ciudades dibujado en una lámina de goma: si se estira la lámina en una dirección, la nube de ciudades se alarga con ella. La covarianza es el inventario de cuánto se extiende la nube en cada dirección; al estirar la lámina hay que rehacer el inventario, y la cuestión es cómo.

La covarianza (con pesos $1/n$) de la tabla $X$ con centro de gravedad $g$ es $\Sigma=\frac1nY^\top Y$, con $Y=X-\mathbf 1g^\top$. Se puede mirar como una forma bilineal sobre los coeficientes de las combinaciones lineales: para $a,c\in\mathbb R^p$,

$$
\operatorname{cov}(a^\top x,\;c^\top x)=a^\top\Sigma c ,\qquad\operatorname{var}(a^\top x)=a^\top\Sigma a\ge0 .\tag{3.2}
$$

La varianza de cualquier combinación se calcula con $\Sigma$, y $\Sigma$ es simétrica y semidefinida positiva. Para saber qué le pasa al transformar la nube, basta una línea.

**Teorema 3.8** (la covarianza se transforma como AΣAᵀ). Si cada individuo pasa de $x_i$ a $x_i'=Ax_i+b$, el centro de gravedad pasa de $g$ a $g'=Ag+b$ y la covarianza de $\Sigma$ a

$$
\Sigma'=A\,\Sigma\,A^\top .\tag{3.3}
$$

El desplazamiento $b$ no interviene. Si $A$ es invertible y $\Sigma$ también, $\Sigma'^{-1}=A^{-\top}\Sigma^{-1}A^{-1}$.

**Demostración · [Teorema 3.8](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html#mv03-covarianza).** Por linealidad de la media, $g'=\sum d_i(Ax_i+b)=Ag+b$. Entonces $x_i'-g'=A(x_i-g)$, y la tabla centrada nueva es $Y'=YA^\top$. Por definición, $\Sigma'=\frac1n{Y'}^\top Y'=\frac1nAY^\top YA^\top=A\Sigma A^\top$. La inversa sale de $(A\Sigma A^\top)^{-1}=A^{-\top}\Sigma^{-1}A^{-1}$, que existe cuando $A$ y $\Sigma$ son invertibles. $\blacksquare$

∎

Hay dos maneras de leer [(3.3)](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html#eq:mv03-sigma). Como forma sobre los **coeficientes** $a$, $\Sigma$ se transforma con $A^\top$: la combinación $a^\top x'=(A^\top a)^\top x$. Como forma sobre los **vectores** $x$, quien manda es $\Sigma^{-1}$, que se transforma con $A^{-1}$: mide longitudes en el espacio de los individuos y cancelará al estiramiento. Es la distinción entre covariante y contravariante del cálculo con tensores.

Con la nube de temperatura y mortalidad estandarizadas ($\rho=0{,}530$), estirar el primer indicador por $2$ y achatar el segundo a la mitad es $A=\operatorname{diag}(2,\tfrac12)$. La covarianza pasa de $\Sigma=\begin{pmatrix}1&0{,}530\\0{,}530&1\end{pmatrix}$ a $\Sigma'=A\Sigma A^\top=\begin{pmatrix}4&0{,}530\\0{,}530&0{,}25\end{pmatrix}$, y calculada punto por punto sobre las 60 ciudades transformadas da la misma matriz. Los valores propios cambian de $1{,}530$ y $0{,}470$ a $4{,}073$ y $0{,}177$.

*Diagrama: **Cómo se transforma cada objeto de la nube.** Al pasar de $x$ a $Ax+b$, la media va a $Ag+b$, la covarianza a $A\Sigma A^\top$ (sin $b$), su inversa a $A^{-\top}\Sigma^{-1}A^{-1}$ y la forma cuadrática de Mahalanobis de una diferencia queda igual; la euclídea cambia por $A^\top A$.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html#03-diagrama-5))

**Proposición 3.9** (la elipse de covarianza se manda a la elipse de covarianza). La transformación $x\mapsto Ax$ lleva la elipse $E_\Sigma=\{x: x^\top\Sigma^{-1}x\le c^2\}$ a $E_{A\Sigma A^\top}$. Si $A$ es ortogonal, los ejes de la elipse nueva son las imágenes de los de la vieja; en general no lo son.

**Demostración · [Proposición 3.9](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html#mv03-elipse).** Si $x'=Ax$, entonces $x'^\top(A\Sigma A^\top)^{-1}x'=x^\top A^\top A^{-\top}\Sigma^{-1}A^{-1}Ax=x^\top\Sigma^{-1}x$: $x\in E_\Sigma$ si y solo si $Ax\in E_{A\Sigma A^\top}$. Los ejes de la primera elipse son los vectores propios $u_k$ de $\Sigma$. Para saber si $Au_k$ es vector propio de la nueva, se calcula $(A\Sigma A^\top)(Au_k)=A\Sigma(A^\top A)u_k$. Si $A^\top A=I$ queda $A\Sigma u_k=\lambda_kAu_k$: sí lo es. Si $A^\top A\neq I$, aparece un factor $A^\top A$ entre $\Sigma$ y $u_k$ y en general el resultado no es un múltiplo de $Au_k$. En el ejemplo, la imagen del eje viejo forma $14{,}0^\circ$ con el eje horizontal y el eje de la elipse nueva forma $7{,}9^\circ$. $\blacksquare$

∎

La figura de abajo lo muestra con ese ejemplo, y el laboratorio deja elegir $A$ y recorrer el cálculo en cuatro pasos. Que la elipse vaya a la elipse es, en el fondo, la invarianza de la distancia de Mahalanobis, que se demuestra enseguida.

*Diagrama: **La elipse transformada.** La nube de temperatura y mortalidad estandarizadas con su elipse y sus ejes (izquierda), y la misma nube tras $A=\operatorname{diag}(2,\tfrac12)$ (derecha): la elipse es la de $A\Sigma A^\top$, pero la imagen del eje viejo (rojo, $14{,}0^\circ$) no coincide con el eje nuevo (verde, $7{,}9^\circ$).* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html#03-diagrama-6))

> **Laboratorio interactivo: El operador de covarianza transformado: aplica una matriz A a la nube y mira cómo la elipse de covarianza se vuelve la de A Σ Aᵀ, paso a paso**
>
> Cuatro pasos con botones: la nube y su $\Sigma$; la aplicación de $A$ a cada punto; la covarianza **calculada** de los puntos nuevos; y la comparación con la **fórmula** $A\Sigma A^\top$, con la diferencia máxima entre las dos matrices. Antes del último paso contesta la predicción: ¿los ejes de la elipse nueva son las imágenes de los viejos? Elige $A$ con los cuatro deslizadores o con los botones. ¿Con qué matrices coinciden el eje nuevo y la imagen del viejo? ¿Qué le pasa a la elipse con la matriz casi singular?
>
> Los pasos: 1) la nube y su Σ; 2) se aplica A a cada punto; 3) se calcula la covarianza de los puntos nuevos; 4) se compara con la fórmula A Σ Aᵀ. Las elipses son las de 2 desviaciones: el conjunto de puntos con distancia de Mahalanobis 2 del centro.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html#03-lab-4

## Formas bilineales y productos internos afines: la métrica de Mahalanobis como invariante

> **Imagínalo así.** Medir la distancia entre dos casas en pasos no sirve si una persona tiene el paso doble que otra, pero medirla en «pasos del caminante» sí: cada uno cuenta cuántas de sus propias zancadas separan las casas, y la proporción entre dos distancias es la misma para todos. La distancia de Mahalanobis mide en la unidad de la propia nube, y por eso nadie puede cambiarla.

Una **forma bilineal** (*bilinear form*) simétrica en $\mathbb R^p$ es una función $B(u,v)=u^\top Mv$ con $M$ simétrica; es un **producto interno** si además $M$ es definida positiva. Cada producto interno define una norma $\|u\|_M=\sqrt{u^\top Mu}$ y una distancia. Las formas bilineales están en [Álgebra lineal avanzada](https://aaramirez.github.io/mate-algebra-lineal-avanzada/10-formas-bilineales.html). La **distancia de Mahalanobis** (*Mahalanobis distance*) es la del producto interno $M=\Sigma^{-1}$ de la propia nube:

$$
d_M(x,y)=\sqrt{(x-y)^\top\Sigma^{-1}(x-y)} .\tag{3.4}
$$

Que $d_M$ es una distancia se demostró en el [cap. 1](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html). Lo nuevo es de qué grupo es invariante.

**Teorema 3.10** (la distancia de Mahalanobis es invariante ante el grupo afín). Sea $\Sigma$ invertible y $(A,b)$ afín con $A$ invertible. Si $x'=Ax+b$ y $y'=Ay+b$, y $d_M'$ usa la covarianza $\Sigma'=A\Sigma A^\top$ de la nube transformada, entonces $d_M'(x',y')=d_M(x,y)$.

**Demostración · [Teorema 3.10](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html#mv03-maha-inv).** Se tiene $x'-y'=A(x-y)$, y $b$ se cancela. Por el teorema [Teorema 3.8](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html#mv03-covarianza), $\Sigma'^{-1}=A^{-\top}\Sigma^{-1}A^{-1}$. Entonces

$$
d_M'(x',y')^2=(x-y)^\top A^\top A^{-\top}\Sigma^{-1}A^{-1}A(x-y)=(x-y)^\top\Sigma^{-1}(x-y)=d_M(x,y)^2,
$$

porque $A^\top A^{-\top}=I$ y $A^{-1}A=I$. $\blacksquare$

∎

Si $A$ **no** es invertible, la nube se aplasta sobre un subespacio, $\Sigma'=A\Sigma A^\top$ es singular y la distancia de Mahalanobis deja de estar definida (el ejercicio 3 lo demuestra). Para la euclídea, en cambio, el grupo es mucho más chico.

**Teorema 3.11** (la euclídea solo es invariante ante isometrías). Una matriz $A$ conserva la norma euclídea ($\|Ax\|=\|x\|$ para todo $x$) si y solo si $A^\top A=I$. Por tanto, la distancia euclídea es invariante ante $x\mapsto Ax+b$ si y solo si $A$ es ortogonal (rotaciones y reflexiones), con $b$ cualquiera.

**Demostración · [Teorema 3.11](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html#mv03-euclidea).** Si $A^\top A=I$, $\|Ax\|^2=x^\top A^\top Ax=\|x\|^2$. Recíprocamente, si $\|Ax\|^2=\|x\|^2$ para todo $x$, con $B=A^\top A-I$ simétrica se tiene $x^\top Bx=0$ para todo $x$. Aplicado a $x=e_i$ da $B_{ii}=0$; aplicado a $e_i+e_j$ da $B_{ii}+2B_{ij}+B_{jj}=0$, o sea $B_{ij}=0$. Entonces $B=0$. La distancia entre $Ax+b$ y $Ay+b$ es $\|A(x-y)\|$, que vale $\|x-y\|$ para todo par si y solo si $A$ conserva normas. $\blacksquare$

∎

Con la tabla de las ciudades, pasar la temperatura a °F y el ingreso a miles de pesos es un elemento del grupo afín con $A$ diagonal. La distancia euclídea entre La Capital y Puerto Alba pasa de $1\,480{,}8$ a $991{,}3$; con una matriz invertible al azar de $15\times15$ (semilla 2026), a $6\,840{,}0$. La estandarizada vale $5{,}952$ antes y después del cambio de unidades (resiste las escalas, no las combinaciones) y la de Mahalanobis, $7{,}0986$ en los tres casos. Para Tres Ríos y Valle Sereno en la nube plana, la euclídea es $1{,}69$ y la de Mahalanobis $2{,}93$: están lejos en la dirección corta de la nube, y esa dirección pesa.

Hay una lectura geométrica de [(3.4)](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html#eq:mv03-maha) que ya se usó en el cap. 1: si se **blanquea** (*whitening*) la nube con $\Sigma^{-1/2}$, es decir, si se cambia de coordenadas a $w=\Sigma^{-1/2}(x-g)$, la covarianza de $w$ es $I$ y $d_M$ es la distancia euclídea de las $w$. Blanquear es la transformación afín que lleva la nube al representante «redondo» de su órbita, y dos nubes de la misma órbita blanqueadas son iguales salvo una rotación o reflexión (el estabilizador de la identidad, $O(p)$, de la proposición [Proposición 3.7](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html#mv03-metricas)). Eso es lo que muestra la última casilla del laboratorio de la órbita.

*Diagrama: **Mahalanobis es la euclídea de la nube blanqueada.** A la izquierda, la nube de ingreso y alquiler con su elipse unidad y Tres Ríos y Valle Sereno a distancia euclídea $1{,}69$. A la derecha, la misma nube tras $\Sigma^{-1/2}(x-g)$: la elipse es un círculo y esas dos ciudades están a $2{,}93$, su distancia de Mahalanobis.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html#03-diagrama-7))

### Práctica (en la terminal): Con SymPy, verifica que la distancia de Mahalanobis es invariante ante x ↦ Ax + b con A invertible y que la euclídea no lo es

Vas a dejar que SymPy haga el álgebra con una $A$ de entradas simbólicas y comprobarás lo mismo con las 60 ciudades. Trabaja en la carpeta `multivariante` del [cap. 1](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html), con el entorno activado (allí están `ciudades.py` y el entorno; si llegas directo, descarga el archivo con `curl`):

```
# Windows
cd $HOME\multivariante
.venv\Scripts\activate
pip install sympy
curl.exe -O https://aaramirez.github.io/mate-multivariante/datos/ciudades.py

# macOS y Linux
cd ~/multivariante
source .venv/bin/activate
pip install sympy
curl -O https://aaramirez.github.io/mate-multivariante/datos/ciudades.py
```

1. Guarda este programa como `invarianza.py` en la carpeta.

```
"""Invarianza de la distancia de Mahalanobis con SymPy y con las 60 ciudades.
Uso: python invarianza.py   (en la carpeta multivariante, con el entorno activado)"""
import numpy as np
import sympy as sp

from ciudades import ciudades, indicadores

# 1. Simbólico, con dos variables: x -> A x + t, con A invertible cualquiera
a, b, c, d = sp.symbols("a b c d", real=True)
s11, s12, s22 = sp.symbols("s11 s12 s22", real=True)
x1, x2, y1, y2, t1, t2 = sp.symbols("x1 x2 y1 y2 t1 t2", real=True)
A = sp.Matrix([[a, b], [c, d]])
Sigma = sp.Matrix([[s11, s12], [s12, s22]])
x, y, t = sp.Matrix([x1, x2]), sp.Matrix([y1, y2]), sp.Matrix([t1, t2])

Sp = A * Sigma * A.T                                   # la covarianza de la nube transformada
print("Σ′ = A Σ Aᵀ, entrada (1,1):", sp.expand(Sp[0, 0]))
print("             entrada (1,2):", sp.expand(Sp[0, 1]))
print("             entrada (2,2):", sp.expand(Sp[1, 1]))

xn, yn = A * x + t, A * y + t
dM2 = ((x - y).T * Sigma.inv() * (x - y))[0]           # Mahalanobis² antes
dM2n = ((xn - yn).T * Sp.inv() * (xn - yn))[0]         # y después, con la covarianza nueva
print("Mahalanobis² nueva − vieja =", sp.simplify(sp.cancel(dM2n - dM2)))

dE2 = ((x - y).T * (x - y))[0]                         # euclídea² antes
dE2n = ((xn - yn).T * (xn - yn))[0]                    # y después
print("AᵀA − I =", sp.expand(A.T * A - sp.eye(2)))
print("euclídea² nueva − vieja = (x−y)ᵀ (AᵀA − I) (x−y):", sp.simplify(dE2n - dE2 - ((x - y).T * (A.T * A - sp.eye(2)) * (x - y))[0]) == 0)
th = sp.symbols("theta", real=True)
giro = {a: sp.cos(th), b: -sp.sin(th), c: sp.sin(th), d: sp.cos(th)}
print("con A una rotación         =", sp.simplify((dE2n - dE2).subs(giro)))

# 2. Con las ciudades: 15 indicadores, una A invertible al azar y un desplazamiento
df = ciudades()
I = indicadores()
X = df[I].to_numpy(float)
n, p = X.shape
rng = np.random.default_rng(2026)
M = rng.normal(size=(p, p))
v = rng.normal(size=p) * 100
Y = X @ M.T + v
S, Sy = np.cov(X.T, bias=True), np.cov(Y.T, bias=True)
print(f"\nnúmero de condición de A = {np.linalg.cond(M):.1f}; máx |Σ′ − AΣAᵀ| relativo = {np.abs(Sy - M @ S @ M.T).max() / np.abs(Sy).max():.1e}")

nombres = df.ciudad.tolist()
i, j = nombres.index("La Capital"), nombres.index("Puerto Alba")

def euclidea(U, k, l):
    return float(np.linalg.norm(U[k] - U[l]))

def mahalanobis(U, k, l, Sig):
    dif = U[k] - U[l]
    return float(np.sqrt(dif @ np.linalg.solve(Sig, dif)))

print(f"La Capital - Puerto Alba   euclídea: {euclidea(X, i, j):9.3f} -> {euclidea(Y, i, j):10.3f}")
print(f"                           Mahalanobis: {mahalanobis(X, i, j, S):9.4f} -> {mahalanobis(Y, i, j, Sy):10.4f}")

# 3. Un cambio de unidades concreto: temperatura a °F e ingreso a miles de pesos
U = np.eye(p)
U[I.index("temperatura"), I.index("temperatura")] = 9 / 5
U[I.index("ingreso"), I.index("ingreso")] = 1 / 1000
f = np.zeros(p)
f[I.index("temperatura")] = 32
W = X @ U.T + f
Sw = np.cov(W.T, bias=True)
print(f"°F y miles de pesos        euclídea: {euclidea(X, i, j):9.3f} -> {euclidea(W, i, j):10.3f}")
print(f"                           Mahalanobis: {mahalanobis(X, i, j, S):9.4f} -> {mahalanobis(W, i, j, Sw):10.4f}")
```

2. Ejecútalo (tarda unos segundos; SymPy es lento al simplificar):

```
python invarianza.py
```

**Qué observar:** que SymPy da `0` para la diferencia de las distancias de Mahalanobis al cuadrado con $A$, $\Sigma$, $x$, $y$ y $t$ simbólicos, y que la diferencia de las euclídeas es exactamente $(x-y)^\top(A^\top A-I)(x-y)$, que se anula para una rotación y no para una $A$ cualquiera. Con las ciudades, la covarianza calculada de la tabla transformada coincide con $A\Sigma A^\top$ hasta $10^{-16}$, la distancia euclídea entre La Capital y Puerto Alba pasa de $1\,480{,}785$ a $6\,839{,}979$ (con la $A$ al azar) y a $991{,}334$ (con °F y miles de pesos), y la de Mahalanobis vale $7{,}0986$ en los tres casos. El cambio de la covarianza compensa exactamente el de las coordenadas.

## Métodos invariantes: qué cambia al centrar, al reducir y al rotar

> **Imagínalo así.** Antes de comparar la estatura de una persona medida en metros con la de otra medida en pies hay que ponerlas en la misma unidad, y antes de compararlas con el promedio del grupo hay que restarlo. Con una tabla son dos pasos, centrar y reducir, y cada uno elimina una parte del grupo afín.

Los tres movimientos básicos de la tabla son tres subgrupos del afín. **Centrar** es una traslación, $X\mapsto X-\mathbf 1g^\top$. **Reducir** es un cambio de escala por variable, $x\mapsto D^{-1}x$ con $D=\operatorname{diag}(\sigma_1,\dots,\sigma_p)$. **Rotar** es multiplicar por una matriz ortogonal, un cambio de ejes. Lo que cada método respeta se resume en tres resultados. El primero ya está en el teorema de la covarianza: la covarianza es invariante ante traslaciones, porque el término $b$ de [(3.3)](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html#eq:mv03-sigma) desaparece.

**Teorema 3.12** (los valores propios de la covarianza: invariantes ante rotaciones, no ante escalas). Si $A$ es ortogonal, $A\Sigma A^\top$ y $\Sigma$ tienen los mismos valores propios y los vectores propios de $A\Sigma A^\top$ son $Au_k$. Recíprocamente, si $A$ es invertible y $A\Sigma A^\top$ tiene los mismos valores propios que $\Sigma$ **para toda** covarianza $\Sigma$, entonces $A$ es ortogonal.

**Demostración · [Teorema 3.12](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html#mv03-propios).** Si $A^\top=A^{-1}$, $A\Sigma A^\top=A\Sigma A^{-1}$ es semejante a $\Sigma$, y semejantes tienen el mismo polinomio característico; además, $\Sigma u_k=\lambda_ku_k$ da $(A\Sigma A^\top)(Au_k)=A\Sigma u_k=\lambda_kAu_k$. Recíprocamente, tomando $\Sigma=I$, que tiene todos sus valores propios iguales a 1, $AA^\top$ debe tener también todos iguales a 1; siendo simétrica y diagonalizable, $AA^\top=I$, y $A$ es ortogonal. $\blacksquare$

∎

Con $\Sigma=I$ y $A=\operatorname{diag}(2,1)$, $A\Sigma A^\top=\operatorname{diag}(4,1)$: las escalas sí cambian los valores propios. Por eso **el análisis de componentes principales (ACP, *principal component analysis*) de covarianzas depende de las unidades**. Con las ciudades, el eje 1 de la matriz de covarianzas lleva el $57{,}20\,\%$ de la inercia y es casi la lluvia, con peso $0{,}780$ (y $-0{,}626$ las horas de sol), porque la lluvia se mide en milímetros, con desviación $589$, mientras la mortalidad tiene desviación $5$. Si la lluvia se expresa en metros, el valor propio mayor baja a $372\,643$ y el eje 1 sube a $59{,}88\,\%$ de la inercia, pero lo domina el **ingreso**, con peso $0{,}887$: otro análisis. Rotar las coordenadas de los 15 indicadores con una matriz ortogonal al azar, en cambio, deja idénticos los valores propios de $S$. El eje 1 de la matriz de correlaciones es el de desarrollo del cap. 4, con $56{,}36\,\%$, y forma un ángulo de $83{,}6^\circ$ con el de covarianzas: las dos preguntas no se parecen.

*Diagrama: **Los pesos de los 15 indicadores en el eje 1.** Con covarianzas ($57{,}20\,\%$), el eje es casi la lluvia ($0{,}78$) y las horas de sol ($-0{,}63$), por sus unidades; con correlaciones ($56{,}36\,\%$), reparte el peso entre canasta, médicos, ingreso, esperanza de vida y empleo informal.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html#03-diagrama-8))

**Teorema 3.13** (la correlación es invariante ante escalas positivas por variable). Sea $D=\operatorname{diag}(d_1,\dots,d_p)$ con todos los $d_j>0$ y $b\in\mathbb R^p$. La matriz de correlaciones de las variables $x_j'=d_jx_j+b_j$ es igual a la de $x$. Si algún $d_j<0$, solo cambia el signo de las correlaciones de $j$.

**Demostración · [Teorema 3.13](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html#mv03-correlacion).** Por el teorema [Teorema 3.8](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html#mv03-covarianza) con $A=D$, $\Sigma'=D\Sigma D$, o sea $\sigma'_{jk}=d_jd_k\sigma_{jk}$. En particular $\sigma'_{jj}=d_j^2\sigma_{jj}$ y $\sqrt{\sigma'_{jj}}=|d_j|\sqrt{\sigma_{jj}}$. Entonces

$$
\rho'_{jk}=\frac{d_jd_k\,\sigma_{jk}}{|d_j|\sqrt{\sigma_{jj}}\;|d_k|\sqrt{\sigma_{kk}}}=\operatorname{sgn}(d_j)\operatorname{sgn}(d_k)\,\rho_{jk}.
$$

Con $d_j,d_k>0$ el factor es $1$. $\blacksquare$

∎

La matriz $R$ pertenece a la geometría de las **escalas positivas con traslaciones**, y los métodos que se construyen con ella (ACP normado, análisis factorial, Ward sobre $Z$) heredan esa invarianza: la correlación entre temperatura y lluvia es $-0{,}9237$ en °C y mm, y $-0{,}9237$ en °F y metros. No es invariante ante rotaciones ni mezclas, que sí respeta la distancia de Mahalanobis; por eso los métodos con $\Sigma^{-1}$ (discriminante de Fisher, $T^2$ de Hotelling, correlación canónica) viven en la geometría afín completa y no necesitan que nadie decida las unidades.

*Diagrama: **Qué magnitud sobrevive a qué grupo.** Ocho magnitudes de la nube de ingreso y alquiler contra cinco grupos, calculadas aplicando tres transformaciones al azar de cada grupo: la media no se conserva con ninguno, la varianza de $x$ solo con traslaciones, la distancia euclídea y los valores propios con isometrías, las razones con similitudes, la correlación con escalas por variable y la distancia de Mahalanobis con todos.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html#03-diagrama-9))

> **Laboratorio interactivo: Clasifica los invariantes: arrastra media, varianza, correlación, distancia euclídea y de Mahalanobis al grupo de transformaciones que las conserva y compruébalo con una transformación al azar**
>
> Ocho fichas (media, varianza de $x$, distancia euclídea, valores propios de $\Sigma$, razón de dos distancias, $\lambda_1/\lambda_2$, correlación y distancia de Mahalanobis) y seis zonas: ninguno, traslaciones, isometrías, similitudes, escalas por variable y afines. Arrastras cada ficha a la zona del **mayor** grupo que no la cambia (o la tocas y tocas la zona). Con «Comprobar», el laboratorio aplica a la nube de ingreso y alquiler tres transformaciones al azar de cada grupo y mide cuánto cambió cada magnitud: te dice qué fichas acertaste, con los porcentajes de cambio. ¿Cuál es la única ficha en la zona de los afines? ¿Por qué la correlación no va con las similitudes?
>
> Fichas sin clasificar: arrástralas a la zona del **mayor grupo** de transformaciones que no cambia esa magnitud (o toca una ficha y luego la zona; con teclado, Enter en la ficha y Enter en la zona). Cada grupo contiene a los de su izquierda en la lista: traslaciones ⊂ isometrías ⊂ similitudes ⊂ afines, y traslaciones ⊂ escalas por variable ⊂ afines.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html#03-lab-3

Con lo anterior se puede elegir método. Si los indicadores están en unidades comparables, basta centrar y usar $S$ (invariante ante isometrías). Si no lo están, se reduce y se usa $R$ (invariante ante escalas por variable). Si además hay redundancia que no debe contar doble (como ingreso y alquiler, con $0{,}858$), se blanquea con $\Sigma^{-1}$ (invariante ante todo el grupo afín, pero $\Sigma^{-1}$ exige más datos y es sensible a la colinealidad). No es una jerarquía de calidad: cada grupo responde a «qué cambios de escritura no deberían alterar mi conclusión». Ward se aplica a $Z$ en el [cap. 9](https://aaramirez.github.io/mate-multivariante/09-conglomerados.html).

*Diagrama: **Qué grupo exige tu problema.** Si las unidades de los indicadores son comparables, se trabaja con covarianzas y distancia euclídea (isometrías); si no, se centra y reduce (escalas por variable); y si la redundancia entre indicadores no debe contar doble, se blanquea con $\Sigma^{-1}$ (grupo afín completo).* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html#03-diagrama-10))

> **En la práctica.** **Dónde vive la invarianza.** `StandardScaler` de scikit-learn centra y reduce la tabla antes de un ACP, de *k*-medias o de una máquina de vectores de soporte (SVM, *support vector machine*), por la razón de este capítulo: sin él, el resultado depende de las unidades. La distancia de Mahalanobis es la base de la detección de valores atípicos multivariantes (con `MinCovDet`, el estimador de covarianza robusto de scikit-learn) y del discriminante lineal. El análisis procrusteano de formas trabaja con las similitudes: quita posición, orientación y tamaño. Las redes convolucionales se construyen con convoluciones porque se les pide invarianza ante traslaciones.

## Ejercicios

**Ejercicio 3.1** ★☆☆. El grupo $S_3$ de las seis permutaciones actúa sobre $\mathbb R^3$ permutando coordenadas. Halla la órbita y el estabilizador del vector $(2,2,5)$ y comprueba la fórmula $|G|=|G\cdot x|\,|G_x|$.

**Pista.** Las órbitas son los distintos ordenamientos del vector. El estabilizador son las permutaciones que no cambian el vector.

**Solución.** La órbita es $\{(2,2,5),(2,5,2),(5,2,2)\}$, de 3 elementos. El estabilizador es $\{e,(1\,2)\}$: la identidad y el intercambio de las dos primeras coordenadas, de 2 elementos. Y $|G|=6=3\cdot2$.

**Ejercicio 3.2** ★☆☆. Una nube tiene $\Sigma=\begin{pmatrix}4&1\\1&2\end{pmatrix}$ y se transforma con $x\mapsto Ax+b$, $A=\begin{pmatrix}1&2\\0&3\end{pmatrix}$, $b=(5,-1)^\top$. Calcula la covarianza de la nube nueva.

**Pista.** Usa $A\Sigma A^\top$; el desplazamiento no entra.

**Solución.** $A\Sigma=\begin{pmatrix}6&5\\3&6\end{pmatrix}$ y $(A\Sigma)A^\top=\begin{pmatrix}6\cdot1+5\cdot2&6\cdot0+5\cdot3\\3\cdot1+6\cdot2&3\cdot0+6\cdot3\end{pmatrix}=\begin{pmatrix}16&15\\15&18\end{pmatrix}$. La covarianza nueva es $\begin{pmatrix}16&15\\15&18\end{pmatrix}$, independiente de $b$.

**Ejercicio 3.3** ★★☆. Demuestra que si $A$ es una matriz $p\times p$ singular, la nube transformada tiene covarianza $A\Sigma A^\top$ singular. ¿Qué pasa entonces con la distancia de Mahalanobis de la nube nueva?

**Pista.** Si $A$ es singular, existe $v\neq0$ con $A^\top v=0$. Calcula $v^\top A\Sigma A^\top v$.

**Solución.** Si $A$ es singular, $A^\top$ también lo es, y hay $v\neq0$ con $A^\top v=0$. Entonces $v^\top(A\Sigma A^\top)v=(A^\top v)^\top\Sigma(A^\top v)=0$, así que la forma cuadrática $A\Sigma A^\top$ se anula en un vector no nulo y no es definida positiva: es singular. Su inversa no existe y la distancia de Mahalanobis, que la necesita, no está definida: la nube se aplastó sobre un subespacio y se perdió una dirección entera.

**Ejercicio 3.4** ★★☆. Con las ciudades, usa solo ingreso y alquiler (en pesos, sin estandarizar). La Capital tiene $(3\,230;\ 1\,840)$ y Puerto Alba, $(2\,130;\ 890)$. Calcula la distancia euclídea entre ellas con el ingreso en pesos y con el ingreso en miles de pesos, y la de Mahalanobis en los dos casos (con $\Sigma$ de pesos con pesos $1/n$, de entradas $300\,378{,}9$; $131\,642{,}8$ y $78\,451{,}6$).

**Pista.** El cambio de unidades es $A=\operatorname{diag}(10^{-3},1)$. La euclídea es la raíz de la suma de cuadrados; la de Mahalanobis, con $\Sigma^{-1}$.

**Solución.** En pesos: $\sqrt{1\,100^2+950^2}=1\,453{,}44$. Con el ingreso en miles: $\sqrt{1{,}1^2+950^2}=950{,}0006$: la distancia cae un tercio porque el ingreso, que pesaba, casi desaparece. La de Mahalanobis, con $\Sigma^{-1}$ de cada escala, vale $3{,}8178$ en los dos casos, porque la covarianza de la tabla en miles es $A\Sigma A^\top$.

**Ejercicio 3.5** ★★☆. Demuestra que la correlación entre $a x+b$ y $c y+d$ es $\operatorname{sgn}(ac)\,\rho_{xy}$.

**Pista.** Usa $\operatorname{cov}(ax+b,cy+d)=ac\operatorname{cov}(x,y)$ y $\operatorname{var}(ax+b)=a^2\operatorname{var}(x)$.

**Solución.** $\rho'=\dfrac{ac\operatorname{cov}(x,y)}{|a|\sigma_x\,|c|\sigma_y}=\dfrac{ac}{|ac|}\rho_{xy}=\operatorname{sgn}(ac)\rho_{xy}$. Con $a,c>0$ no cambia: medir el ingreso en miles de pesos o la temperatura en °F no altera ninguna correlación. Con $ac<0$ cambia de signo (medir desempleo en lugar de empleo, por ejemplo).

**Ejercicio 3.6** ★★★. Demuestra que la correspondencia $AO(p)\mapsto A^{-\top}A^{-1}$, del cociente $GL(p)/O(p)$ a las matrices simétricas definidas positivas, está bien definida y es biyectiva (proposición [Proposición 3.7](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html#mv03-metricas)), y explica por qué $\Sigma^{-1}$ es la métrica de la nube.

**Pista.** Bien definida: si $A'=AQ$ con $Q$ ortogonal, $A'^{-\top}A'^{-1}=A^{-\top}Q^{-\top}Q^{-1}A^{-1}$. Inyectiva: si dos $A$ dan la misma $M$, $A_2A_1^{-1}$ conserva la identidad.

**Solución.** Si $A'=AQ$ con $Q^\top Q=I$, $A'^{-\top}A'^{-1}=A^{-\top}Q^{-\top}Q^{-1}A^{-1}=A^{-\top}A^{-1}$, pues $Q^{-\top}Q^{-1}=(QQ^\top)^{-1}=I$: la imagen depende solo de la clase. Inyectividad: si $A_1^{-\top}A_1^{-1}=A_2^{-\top}A_2^{-1}$, entonces $C=A_2^{-1}A_1$ cumple $C^\top C=A_1^\top A_2^{-\top}A_2^{-1}A_1=I$, es ortogonal y $A_1=A_2C$ está en la misma clase. Sobreyectividad: la factorización $M=C^\top C$ con $A=C^{-1}$. La nube de covarianza $\Sigma$ elige el punto $\Sigma^{-1}\leftrightarrow A=\Sigma^{1/2}$ de $GL(p)/O(p)$, es decir, la métrica que la lleva al representante redondo: la de Mahalanobis.

**Ejercicio 3.7** ★★☆. Con las ciudades, expresa la lluvia en metros (divide por $1\,000$). Con la matriz de covarianzas de los 15 indicadores, ¿cuántos valores propios cambian? ¿Qué indicador domina ahora el eje 1 y con qué peso? ¿Cambia la matriz de correlaciones?

**Pista.** Es la transformación $A=\operatorname{diag}(1,10^{-3},1,\dots,1)$. Calcula $S'$ y $R'$ con `numpy` y mira los pesos del primer vector propio.

**Solución.** Cambian los 15 valores propios (el cambio de una escala no es una rotación): el mayor pasa de $554\,079$ a $372\,643$ y el eje 1 sube de $57{,}20\,\%$ a $59{,}88\,\%$, y ahora lo domina el **ingreso**, con peso $0{,}887$ (ya no la lluvia, que quedó con desviación $0{,}59$). La matriz de correlaciones **no cambia**: es invariante ante escalas positivas por variable (teorema [Teorema 3.13](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html#mv03-correlacion)).

## Con la IA

### Prompt para la IA: Revisa la invarianza de mi método

```
Te paso el nombre de un método estadístico que uso y el tipo de variables de mi tabla. Dime, en este orden: 1) ante qué grupo de transformaciones es invariante (traslaciones, rotaciones, escalas por variable, afines invertibles), con una demostración corta; 2) un ejemplo numérico pequeño en el que cambiar de unidades altere el resultado si no lo es; 3) qué preprocesamiento (centrar, reducir, blanquear) lo vuelve invariante ante un grupo más grande y qué se pierde; y 4) qué hipótesis de mis datos decidirían cuál conviene.
```

## La idea clave

Una cantidad estadística solo tiene sentido ante las transformaciones que deja pasar, y esas forman un grupo que actúa sobre las nubes: las órbitas son las clases de nubes «iguales» (en el grupo afín, un subespacio de $\mathbb R^n$) y lo constante en una órbita es un invariante. La covarianza se transforma como $A\Sigma A^\top$; la distancia de Mahalanobis es invariante ante **todo** el grupo afín, la euclídea solo ante isometrías, los valores propios de $\Sigma$ ante rotaciones y la correlación ante escalas positivas por variable. Con las ciudades: La Capital y Puerto Alba están a $7{,}0986$ en Mahalanobis por mucho que se cambien unidades o ejes, y a $1\,480{,}8$, $991{,}3$ o $6\,840{,}0$ en la euclídea; el ACP de covarianzas y el de correlaciones miran ejes casi perpendiculares ($83{,}6^\circ$).

*Un método estadístico hereda la geometría del grupo de transformaciones ante el cual es invariante.*

## Pruébate

### Pruébate

- **¿Qué es una órbita?**
  Respuesta: El conjunto de los puntos a los que un grupo puede llevar un punto dado. Las órbitas parten el conjunto en clases de equivalencia.
- **¿Qué dice el teorema de órbita y estabilizador?**
  Respuesta: Con un grupo finito, $|G|=|\text{órbita}|\cdot|\text{estabilizador}|$: cuanto más simetría tiene un punto, más pequeña su órbita.
- **¿Qué es la órbita afín de una nube?**
  Respuesta: Todas las maneras de reescribir la misma tabla con otras unidades, orígenes o combinaciones; equivale a un subespacio de dimensión $p$ de $\mathbb R^n$.
- **¿Cómo se transforma la covarianza al pasar de $x$ a $Ax+b$?**
  Respuesta: Como $A\Sigma A^\top$; el desplazamiento $b$ no interviene.
- **¿Por qué la distancia de Mahalanobis es invariante ante el grupo afín?**
  Respuesta: Porque la covarianza nueva es $A\Sigma A^\top$ y su inversa $A^{-\top}\Sigma^{-1}A^{-1}$ cancela exactamente a $A$ en $(x-y)^\top\Sigma^{-1}(x-y)$.
- **¿Qué cambia entre el ACP de covarianzas y el de correlaciones?**
  Respuesta: El de correlaciones es invariante ante escalas por variable; el de covarianzas, solo ante isometrías.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es un grupo de Lie y por qué $GL(p)$ y $O(p)$ lo son?
   Pista: busca «Lie group GL(n) O(n) homogeneous space».
2. ¿Cómo se hace estadística con matrices de covarianza como puntos de una variedad (la geometría afín-invariante de las matrices definidas positivas)?
   Pista: busca «affine-invariant metric symmetric positive definite matrices Riemannian».
3. ¿Cómo se contrasta la normalidad multivariante y bajo qué transformaciones es invariante la prueba?
   Pista: busca «Mardia test multivariate normality skewness kurtosis affine invariant».
4. ¿Cómo se construyen invariantes completos de una órbita (por ejemplo, de una nube bajo rotaciones)?
   Pista: busca «complete invariants group action orbit separating».
5. ¿Qué invarianzas tiene la mediana multivariante, o la profundidad de datos de Tukey?
   Pista: busca «Tukey depth multivariate median affine equivariant».

## Para saber más

### Para saber más

- [Erlangen program](https://en.wikipedia.org/wiki/Erlangen_program) · la propuesta de Klein de definir una geometría por su grupo de simetrías, en inglés
- [Group action](https://en.wikipedia.org/wiki/Group_action) · acciones, órbitas y estabilizadores, en inglés
- [Orbit-stabilizer theorem](https://en.wikipedia.org/wiki/Orbit%E2%80%93stabilizer_theorem) · el teorema de la sección 1, en inglés
- [Mahalanobis distance](https://en.wikipedia.org/wiki/Mahalanobis_distance) · definición, blanqueado y usos, en inglés
- [Affine transformation](https://en.wikipedia.org/wiki/Affine_transformation) · el grupo afín y lo que conserva, en inglés
- [StandardScaler en scikit-learn](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.StandardScaler.html) · centrar y reducir una tabla antes de un método
- [SymPy](https://docs.sympy.org/latest/index.html) · documentación del álgebra simbólica de la práctica
