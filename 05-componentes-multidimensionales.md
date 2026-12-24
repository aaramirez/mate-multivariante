---
titulo: "Componentes principales multidimensionales y la variedad de Grassmann"
curso: "Análisis multivariante"
posicion: "Capítulo 05 de 11"
url: https://aaramirez.github.io/mate-multivariante/05-componentes-multidimensionales.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Componentes principales multidimensionales y la variedad de Grassmann

*El plano de los dos primeros ejes guarda el $78{,}34\,\%$ de la inercia de las 60 ciudades. Entre todos los planos de $\mathbb R^{15}$ es el mejor, y ningún plano al azar se le acerca. Pero si se remuestrean las ciudades, el plano de los ejes 1 y 2 se mueve una mediana de $7{,}18^\circ$ y el eje 3, de $11{,}66^\circ$. Lo que decide la estabilidad no es ser plano o ser eje, sino el hueco entre valores propios: en el trío del clima el eje 1 se mueve $0{,}17^\circ$ y los ejes 2 y 3, separados por un hueco mínimo, $15{,}85^\circ$, mientras el plano que generan se queda en $0{,}17^\circ$. Este capítulo mira el análisis de componentes principales como la **elección de un k-plano** entre todos los posibles, prueba por qué el mejor es el de los k primeros ejes (Ky Fan), estudia el espacio de todos los k-planos (la variedad de Grassmann), mide la distancia entre planos con los ángulos principales y explica con el teorema de Davis y Kahan por qué la estabilidad la manda el hueco entre valores propios.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-multivariante/05-componentes-multidimensionales.html.

El material de Matemática está en proceso de curado: puede tener errores.

En el [cap. 4](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html) el análisis de componentes principales (ACP, *principal component analysis*) dio dos ejes con nombre, el desarrollo y el clima, y un plano que muestra el $78{,}34\,\%$ de la inercia de las 60 ciudades. Allí los ejes se calcularon uno tras otro: el primero maximiza la inercia, el segundo lo hace en lo que queda. Este capítulo da un paso atrás y hace otra pregunta: ¿qué se está eligiendo, en realidad? La respuesta es un **subespacio**. Un plano de $\mathbb R^{15}$ es un punto de un espacio, el de todos los planos, con su geometría y sus distancias, y el ACP es la solución de un problema de optimización sobre ese espacio. Ver el método así explica por qué el plano principal es robusto cuando los ejes sueltos no lo son.

**Observación 5.1** (Lo que se usa del cap. 4). La tabla estandarizada $Z$ de 60 ciudades por 15 indicadores y su matriz de correlaciones $R$, con pesos $1/n$. Sus valores propios son $\lambda_1,\dots,\lambda_{15}$ (los cinco primeros: $8{,}4533$; $3{,}2971$; $1{,}2849$; $0{,}5820$; $0{,}2919$, de suma total $15$) y sus vectores propios $u_1,\dots,u_{15}$. La descomposición en valores singulares (SVD, *singular value decomposition*) y la tripleta $(X,M,D)$ son del [cap. 2](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html); aquí no se vuelven a demostrar.

## Componentes principales en R²: la elipse de dispersión

> **Imagínalo así.** Una sombra proyectada en el suelo por una bandeja redonda, vista desde arriba, es un óvalo cuando la bandeja se inclina. Hay una dirección en la que el óvalo es más largo y otra, perpendicular, en la que es más corto. Si la bandeja se pone plana, la sombra es un círculo y no hay una dirección «más larga»: cualquiera sirve. Una nube de puntos en el plano tiene su óvalo, la elipse de dispersión, y el mismo problema.

Una nube de puntos con covarianza $\Sigma$ de $2\times2$ (definida positiva) tiene como **elipse de dispersión** (*dispersion ellipse*) el conjunto $\{x: x^\top\Sigma^{-1}x=c^2\}$, de puntos a distancia de Mahalanobis $c$ del centro: con $c=1$ y $c=2$ se dibujan las de la figura. Es la imagen del círculo unidad por $\Sigma^{1/2}$, y su forma depende de $\Sigma$ así.

**Proposición 5.2** (los ejes de la elipse). Los ejes de la elipse $x^\top\Sigma^{-1}x=c^2$ son las rectas generadas por los vectores propios de $\Sigma$, y sus semiejes miden $c\sqrt{\lambda_1}$ y $c\sqrt{\lambda_2}$. El eje mayor forma con el eje $x$ el ángulo $\theta$ dado por $\tan2\theta=2\sigma_{xy}/(\sigma_{xx}-\sigma_{yy})$. Si $\lambda_1=\lambda_2$ (es decir, $\sigma_{xx}=\sigma_{yy}$ y $\sigma_{xy}=0$), la elipse es un círculo y todas las direcciones son ejes.

**Demostración · [Proposición 5.2](https://aaramirez.github.io/mate-multivariante/05-componentes-multidimensionales.html#mv05-elipse).** Con $\Sigma=U\Lambda U^\top$, el cambio $y=U^\top x$ lleva la ecuación a $y_1^2/\lambda_1+y_2^2/\lambda_2=c^2$, una elipse con semiejes $c\sqrt{\lambda_i}$ sobre los ejes $y_i$, o sea, sobre las direcciones $u_i$. Para el ángulo, la varianza en la dirección $\theta$ es $f(\theta)=\sigma_{xx}\cos^2\theta+2\sigma_{xy}\sin\theta\cos\theta+\sigma_{yy}\sin^2\theta$, y su derivada, $f'(\theta)=-(\sigma_{xx}-\sigma_{yy})\sin2\theta+2\sigma_{xy}\cos2\theta$, se anula en $\tan2\theta=2\sigma_{xy}/(\sigma_{xx}-\sigma_{yy})$, lo que da los dos ángulos extremos, separados $90^\circ$. Si $\sigma_{xx}=\sigma_{yy}$ y $\sigma_{xy}=0$, $f$ es constante y no hay un ángulo preferido. $\blacksquare$

∎

Con ingreso y alquiler estandarizados de las 60 ciudades, $\rho=0{,}858$, los valores propios son $1+\rho=1{,}858$ y $1-\rho=0{,}142$ y el eje mayor está a $45^\circ$: es una elipse alargada que retiene el $92{,}9\,\%$ de la inercia en un solo eje, y cualquier muestra de ciudades la inclina muy poco. Con **sol** y **viaje al trabajo**, $\rho=0{,}006$: valores propios $1{,}006$ y $0{,}994$, una elipse casi circular. Con variables estandarizadas, los ejes son siempre $\pm45^\circ$, y lo único que decide cuál es el mayor es el signo de $\rho$. En 200 remuestras de las 60 ciudades, el eje 1 de ese par apuntó a $45^\circ$ en el $44{,}5\,\%$ de los casos y a $135^\circ$ en el resto: el ruido tira una moneda. El primer eje de esa nube no es un descubrimiento, es un sorteo. Lo único firme es el **plano** entero.

*Diagrama: **Una elipse firme y un círculo sin eje.** Ingreso y alquiler estandarizados ($\rho=0{,}858$): valores propios $1{,}858$ y $0{,}142$, un eje principal de $45^\circ$ que guarda el $92{,}9\,\%$. Sol y viaje al trabajo ($\rho=0{,}006$): valores propios $1{,}006$ y $0{,}994$; los ejes existen en el papel pero cualquier dirección guarda lo mismo.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/05-componentes-multidimensionales.html#05-diagrama-1))

> **Laboratorio interactivo: La elipse de dispersión en R²: mueve la correlación y las varianzas y mira cómo los ejes son los vectores propios, y cómo quedan indeterminados cuando la elipse se vuelve círculo**
>
> Eliges $\sigma_x$, $\sigma_y$ y $\rho$, y el laboratorio sortea una nube normal con esa covarianza (semilla 2026), dibuja las elipses de 1 y 2 desviaciones, los ejes de la población (verde), el eje de la muestra (naranja) y los ejes de 60 remuestras (violeta), con los valores propios y el hueco $\lambda_1-\lambda_2$. Lleva $\sigma_x=\sigma_y$ y $\rho$ a $0$ con el botón «Círculo»: ¿hacia dónde apuntan los ejes violeta? Con $\rho=0{,}4$, ¿cuánto hay que acercar $\sigma_y$ a $\sigma_x$ para que el abanico se abra? ¿Qué tamaño de muestra lo cierra?
>
> La nube de n puntos sale de una normal con esas desviaciones y esa correlación (misma semilla, mismos números base). La elipse tiene 1 y 2 desviaciones; sus ejes son los vectores propios de Σ. El abanico violeta son los ejes principales de 60 remuestras de la muestra: cuando la elipse se vuelve círculo, apuntan en todas direcciones.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/05-componentes-multidimensionales.html#05-lab-4

El ACP del cap. 4 nace de este caso: la elipse tiene dos ejes y el análisis los busca en la de $15$ dimensiones. El resto del capítulo sigue ese paso, de dos dimensiones a $p$.

## Dispersión multidimensional: el mejor k-plano en Rⁿ

> **Imagínalo así.** Fotografiar una escultura desde un solo ángulo muestra una cara; desde dos, el volumen se adivina mejor. De todas las fotos posibles, la mejor es la que muestra a los puntos más separados entre sí, porque es la que menos aplasta. Y esa misma foto es la que, de todas, más se parece a la escultura: lo que sobra es lo que se pierde.

Sea una nube centrada de $n$ puntos en $\mathbb R^p$ con covarianza $\Sigma$ de valores propios $\lambda_1\ge\dots\ge\lambda_p\ge0$ y vectores propios $u_1,\dots,u_p$. Un **k-plano** (*k-plane*) es un subespacio $W\subset\mathbb R^p$ de dimensión $k$ (por el origen, que es el centro de la nube). Se representa con un **proyector** (*projector*) $P$ de rango $k$: simétrico, $P^2=P$, $\operatorname{tr}P=k$. Si $Q$ es una matriz de $p\times k$ con columnas ortonormales que generan $W$, entonces $P=QQ^\top$. La **inercia retenida** por $W$ es la varianza de las proyecciones:

$$
\mathcal I(W)=\operatorname{tr}\bigl(P\Sigma\bigr)=\operatorname{tr}\bigl(Q^\top\Sigma Q\bigr).\tag{5.1}
$$

El problema es encontrar el $W$ que la hace máxima. La respuesta del cap. 4 era «los $k$ primeros ejes»; aquí se prueba que lo es entre **todos** los subespacios, de una sola vez y sin ir eje por eje.

**Teorema 5.3** (desigualdad de Ky Fan). Para todo proyector $P$ de rango $k$, $\operatorname{tr}(P\Sigma)\le\lambda_1+\dots+\lambda_k$. La igualdad se da cuando $W$ es el subespacio generado por $u_1,\dots,u_k$, y si $\lambda_k>\lambda_{k+1}$, **solo** entonces.

**Demostración · [Teorema 5.3](https://aaramirez.github.io/mate-multivariante/05-componentes-multidimensionales.html#mv05-kyfan).** Se escribe $\Sigma=U\Lambda U^\top$ y $Q$ como antes. La matriz $W_0=U^\top Q$ de $p\times k$ tiene columnas ortonormales, y $\operatorname{tr}(Q^\top\Sigma Q)=\operatorname{tr}(W_0^\top\Lambda W_0)=\sum_{i=1}^p\lambda_ic_i$, con $c_i=\sum_jW_{0,ij}^2$ la norma al cuadrado de la fila $i$. Hay dos datos sobre los $c_i$: $\sum_ic_i=\|W_0\|_F^2=k$, y $0\le c_i\le1$, porque $c_i$ es la entrada diagonal $(W_0W_0^\top)_{ii}$ de un proyector. Con ellos,

$$
\sum_{i}\lambda_ic_i-\sum_{i\le k}\lambda_i=\sum_{i\le k}\lambda_i(c_i-1)+\sum_{i>k}\lambda_ic_i\le\lambda_k\sum_{i\le k}(c_i-1)+\lambda_{k+1}\sum_{i>k}c_i,
$$

porque $c_i-1\le0$ y $\lambda_i\ge\lambda_k$ si $i\le k$, y $\lambda_i\le\lambda_{k+1}$ si $i>k$. Como $\sum_{i\le k}(c_i-1)=-\sum_{i>k}c_i$, el lado derecho es $(\lambda_{k+1}-\lambda_k)\sum_{i>k}c_i\le0$. Esto prueba la desigualdad. Si $\lambda_k>\lambda_{k+1}$, la igualdad exige $\sum_{i>k}c_i=0$: las filas $k+1,\dots,p$ de $W_0$ son cero, o sea $Q$ es combinación de $u_1,\dots,u_k$, y como tiene $k$ columnas independientes, genera ese subespacio. $\blacksquare$

∎

Dos consecuencias. La primera es que el mejor $k$-plano es el que da el ACP, y su inercia es la suma de los $k$ primeros valores propios; no importa en qué orden se busquen los ejes. La segunda es el vínculo con el cap. 2: como $\|x\|^2=\|Px\|^2+\|(I-P)x\|^2$ para todo punto $x$, maximizar lo retenido es minimizar lo perdido, y el mejor plano para Hotelling es también el de Pearson, con cualquier $k$. Con las ciudades, La Capital tiene $\|z\|^2=75{,}06$ en los 15 indicadores y $67{,}80$ de esa norma al cuadrado cae sobre el plano 1-2 (un $\cos^2$ de $0{,}903$); se pierden $7{,}25$.

*Diagrama: **El mejor k-plano en cuatro pasos.** Un $k$-plano es un proyector $P$ de rango $k$; la inercia que retiene es $\operatorname{tr}(P\Sigma)$; Ky Fan la acota por $\lambda_1+\dots+\lambda_k$ para todos los $P$ a la vez, y la cota se alcanza en el plano de los $k$ primeros ejes. Con las ciudades: $56{,}36\,\%$, $78{,}34\,\%$ y $86{,}90\,\%$ para $k=1,2,3$.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/05-componentes-multidimensionales.html#05-diagrama-2))

*Diagrama: **Pitágoras para el plano.** La Capital, como vector de $\mathbb R^{15}$: la parte que cae sobre el plano de los ejes 1 y 2 ($67{,}80$, el $90{,}3\,\%$) más la parte perpendicular al plano ($7{,}25$) suman $\|z\|^2=75{,}06$.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/05-componentes-multidimensionales.html#05-diagrama-3))

¿Es mucho el $78{,}34\,\%$? Se compara con los planos que no se eligieron: $20\,000$ planos al azar de $\mathbb R^{15}$ (semilla 2026) retienen en promedio el $13{,}3\,\%$, que es $k/p=2/15$ (por simetría, el promedio de $\operatorname{tr}(P\Sigma)$ sobre planos al azar es $\frac kp\operatorname{tr}\Sigma$), y el mejor de los $20\,000$ llegó a $50{,}9\,\%$. El plano 1-3, que cambia el eje 2 por el 3, retiene $64{,}92\,\%$, y ninguno de los $20\,000$ planos al azar lo alcanza. El plano principal no es una elección entre otras comparables: está fuera de la distribución.

*Diagrama: **Planos al azar contra el plano principal.** Inercia retenida por $20\,000$ planos al azar de $\mathbb R^{15}$: promedio $13{,}3\,\%$, máximo $50{,}9\,\%$. El plano de los ejes 1 y 3 retiene $64{,}9\,\%$ y el de los ejes 1 y 2, $78{,}3\,\%$.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/05-componentes-multidimensionales.html#05-diagrama-4))

## La variedad de Grassmann: el espacio de todos los k-planos

> **Imagínalo así.** Una recta por el origen en el espacio es una dirección, y dos direcciones opuestas, norte y sur, son la misma recta. Si se fija cada recta con un punto de la esfera, hay que identificar cada punto con su opuesto. Un mapa del conjunto de todas las rectas es una esfera «pegada» consigo misma por los antípodas, un objeto con la misma geometría local que un plano y una forma global distinta.

El conjunto de todos los $k$-planos de $\mathbb R^p$ es la **variedad** (*manifold*) **de Grassmann** (*Grassmannian*) $G(k,p)$. Es un espacio de la misma naturaleza que lo que se vio en el [cap. 3](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html): una órbita. El grupo ortogonal $O(p)$ actúa sobre los $k$-planos girándolos, y esa acción es **transitiva**: dos $k$-planos cualesquiera se llevan uno al otro con un giro (se completa una base ortonormal de cada uno y se manda una a la otra). El estabilizador del plano $E=\operatorname{span}(e_1,\dots,e_k)$ son los giros que lo dejan en su sitio, es decir, un giro de $E$ por un giro de su complemento: $O(k)\times O(p-k)$. Entonces $G(k,p)=O(p)/\bigl(O(k)\times O(p-k)\bigr)$, un cociente, y como en el teorema de órbita y estabilizador, la dimensión se obtiene restando. En el [cap. 3](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html) la forma de una nube aparecía como un subespacio de $\mathbb R^n$ (una coordenada por ciudad); es el mismo objeto visto por dualidad, porque la SVD de la tabla da a la vez el plano de ejes en $\mathbb R^p$ y el de ciudades en $\mathbb R^n$. Aquí basta trabajar en $\mathbb R^p$.

**Proposición 5.4** (la dimensión de la Grassmanniana). $G(k,p)$ es una variedad de dimensión $k(p-k)$. Cerca de un plano $E$, los planos $W$ que no cortan a $E^\perp$ más que en el origen son exactamente las **gráficas** $W(A)=\{(x,Ax): x\in E\}$ de las matrices $A$ de $(p-k)\times k$, y $A$ los determina de forma única.

**Demostración · [Proposición 5.4](https://aaramirez.github.io/mate-multivariante/05-componentes-multidimensionales.html#mv05-dim).** La dimensión de $O(m)$ es $m(m-1)/2$ (las matrices antisimétricas). Entonces

$$
\dim G(k,p)=\tfrac{p(p-1)}2-\tfrac{k(k-1)}2-\tfrac{(p-k)(p-k-1)}2=\tfrac{2pk-2k^2}2=k(p-k).
$$

Para las gráficas: si $W\cap E^\perp=\{0\}$, la proyección ortogonal $\pi_E:W\to E$ es inyectiva y, por dimensión, un isomorfismo; entonces cada $x\in E$ tiene un único $w\in W$ con $\pi_E(w)=x$, y $A=\pi_{E^\perp}\circ(\pi_E|_W)^{-1}$ es una matriz de $(p-k)\times k$ con $W=W(A)$. Recíprocamente, cada $A$ da un plano así. $\blacksquare$

∎

Las entradas de $A$ son las **coordenadas locales**: cerca de $E$ son pequeñas, y lejos de $E$ crecen, hasta que el plano se vuelve perpendicular a $E$ y la carta (*chart*) deja de valer. Entonces se cambia de carta (otro eje de referencia). Con ello $G(2,15)$ tiene $26$ dimensiones, $G(3,15)$ tiene $36$ y $G(1,3)$, la de las rectas de $\mathbb R^3$, tiene $2$, como la esfera, pero no es una esfera: cada recta aparece dos veces (con $u$ y con $-u$), y por eso es el **plano proyectivo** (*projective plane*), sin borde, que no se puede orientar.

*Diagrama: **El espacio de todas las rectas de $\mathbb R^3$.** Cada recta corta a la esfera en dos puntos opuestos: basta un hemisferio visto desde arriba como un disco, con los puntos opuestos del borde pegados. A la derecha, las dimensiones $k(p-k)$ de varias Grassmannianas, entre ellas la de los planos de las 15 variables de las ciudades, $26$.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/05-componentes-multidimensionales.html#05-diagrama-5))

*Diagrama: **Un k-plano como gráfica de una matriz.** El plano cercano a $E$ es $W(A)=\{(x,Ax)\}$, con $k(p-k)$ coordenadas. En $\mathbb R^3$ la recta de dirección $(1,a,b)$ tiene coordenadas $(a,b)$. Una carta no cubre todo: cuando la recta se vuelve perpendicular al eje de referencia, hay que cambiar de carta.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/05-componentes-multidimensionales.html#05-diagrama-6))

## La inercia como función sobre la Grassmanniana y sus puntos críticos

> **Imagínalo así.** En un paisaje de montañas, los lugares donde un caminante no sube ni baja con un paso pequeño son las cumbres, los valles y los pasos entre montañas. Son pocos, y los reconoce quien sabe leer el relieve. La inercia es el relieve de la Grassmanniana, y sus lugares planos tienen una descripción exacta.

La inercia [(5.1)](https://aaramirez.github.io/mate-multivariante/05-componentes-multidimensionales.html#eq:mv05-inercia) es una función de $G(k,p)$ en $\mathbb R$. Su relieve se puede leer completo, porque sus puntos críticos tienen una descripción algebraica. Un subespacio $W$ es **invariante** (*invariant*) por $\Sigma$ si $\Sigma W\subseteq W$, y esto ocurre cuando $W$ está generado por $k$ vectores propios.

**Teorema 5.5** (puntos críticos de la inercia). Un $k$-plano $W$ es un punto crítico de $\mathcal I$ en $G(k,p)$ si y solo si es invariante por $\Sigma$. Si los valores propios son distintos, hay exactamente $\binom pk$ puntos críticos, uno por cada elección de $k$ vectores propios. En el que corresponde al conjunto $S$ de índices, la forma cuadrática de segundo orden tiene coeficientes $\lambda_j-\lambda_i$ con $i\in S$, $j\notin S$ (el hessiano, *Hessian*, vale el doble).

**Demostración · [Teorema 5.5](https://aaramirez.github.io/mate-multivariante/05-componentes-multidimensionales.html#mv05-criticos).** Se toma una base ortonormal de $\mathbb R^p$ cuyos $k$ primeros vectores generan $W=E$, y se escribe $\Sigma=\begin{pmatrix}\Sigma_{11}&\Sigma_{12}\\\Sigma_{21}&\Sigma_{22}\end{pmatrix}$ en esa base. Los planos cercanos son $W(A)$, con proyector $P(A)=\begin{pmatrix}I\\A\end{pmatrix}(I+A^\top A)^{-1}\begin{pmatrix}I&A^\top\end{pmatrix}$. Con $(I+A^\top A)^{-1}=I-A^\top A+\cdots$ y al multiplicar,

$$
P(A)=\begin{pmatrix}I&A^\top\\A&0\end{pmatrix}+\begin{pmatrix}-A^\top A&0\\0&AA^\top\end{pmatrix}+(\text{orden }3),
$$

y entonces

$$
\mathcal I(W(A))=\operatorname{tr}\Sigma_{11}+2\operatorname{tr}(\Sigma_{12}A)+\bigl[\operatorname{tr}(AA^\top\Sigma_{22})-\operatorname{tr}(A^\top A\,\Sigma_{11})\bigr]+\cdots
$$

El término de primer orden es nulo para toda $A$ si y solo si $\Sigma_{12}=0$, es decir, si $\Sigma E\subseteq E$ (invariante). En ese caso, con la base de vectores propios, $\Sigma_{11}=\operatorname{diag}(\lambda_i)_{i\in S}$ y $\Sigma_{22}=\operatorname{diag}(\lambda_j)_{j\notin S}$, y el término de segundo orden es $\sum_{i\in S,\,j\notin S}(\lambda_j-\lambda_i)A_{ji}^2$. $\blacksquare$

∎

La parte de segundo orden dice más que la clasificación. El plano de los $k$ primeros ejes tiene $\lambda_j-\lambda_i<0$ en todas las direcciones: es un **máximo**, y el relieve cae a su alrededor con un coeficiente de curvatura mínimo de $\lambda_k-\lambda_{k+1}$. El de los $k$ últimos es un mínimo. Todos los demás tienen direcciones que suben y direcciones que bajan: son **puntos silla** (*saddle points*). En $G(1,3)$ con $\lambda=(8{,}45;\,3{,}30;\,1{,}28)$, las tres componentes de las ciudades, hay tres puntos críticos: el eje 1 (máximo, $8{,}4533$), el eje 2 (silla, $3{,}2971$) y el eje 3 (mínimo, $1{,}2849$). Y si $\lambda_1=\lambda_2$, el máximo no es un punto sino una circunferencia: todas las rectas del plano $\operatorname{span}(u_1,u_2)$. El ACP no tiene dónde apoyarse para elegir un eje sobre ese círculo, que es lo que se vio con sol y viaje; en cambio, el plano $\operatorname{span}(u_1,u_2)$ sigue siendo un punto aislado de $G(2,3)$.

*Diagrama: **El paisaje de la inercia en $G(1,3)$.** Inercia retenida por la recta $u$ en el espacio de los tres primeros ejes, sobre el disco de las direcciones (visto desde el eje 3): el eje 1 es el máximo ($8{,}4533$), el eje 2 un punto silla ($3{,}2971$) y el eje 3 el mínimo ($1{,}2849$). No hay más puntos críticos.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/05-componentes-multidimensionales.html#05-diagrama-7))

> **Laboratorio interactivo: Mueve una recta o un plano por la esfera de direcciones en R³ y mira la inercia que retiene como un paisaje con su máximo**
>
> En el espacio de los tres primeros ejes de las ciudades, con $\operatorname{cov}=\operatorname{diag}(8{,}4533;\,3{,}2971;\,1{,}2849)$, eliges la dirección $u$ de una recta (o la normal de un plano) con los deslizadores o haciendo clic en el mapa, y ves la inercia retenida, la nube con las proyecciones y los residuos, y los tres puntos críticos. Lleva $u$ cerca del eje 2: ¿la inercia sube o baja si te mueves hacia el eje 1? ¿Y hacia el 3? Pasa a «plano» y compara los máximos y mínimos con los de la recta.
>
> Arriba: cada punto del círculo es una dirección u (los puntos opuestos son la misma recta o el mismo plano) y su color, la inercia que capta; haz clic o arrastra para elegirla, o usa los deslizadores. Abajo: la nube de las 60 ciudades en los tres primeros ejes principales; arrástrala para girarla y toca una ciudad para ver su nombre.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/05-componentes-multidimensionales.html#05-lab-1

## Ángulos principales entre subespacios y la estabilidad de un plano principal

> **Imagínalo así.** Dos puertas abiertas en una sala forman un ángulo en la bisagra, pero dos planos del espacio de cuatro dimensiones pueden estar inclinados entre sí de dos maneras a la vez, como un cuaderno que se abre y se tuerce. Para medir la inclinación entera hacen falta tantos ángulos como dimensiones tienen los planos.

Para saber si el plano 1-2 de una remuestra es parecido al de la tabla completa, hay que medir **cuánto se separan dos subespacios**. Con rectas basta un ángulo; con planos hacen falta dos. Sean $W_1$ y $W_2$ dos $k$-planos con bases ortonormales $Q_1$ y $Q_2$. Los **ángulos principales** (*principal angles*) $0\le\theta_1\le\dots\le\theta_k\le\pi/2$ se definen uno tras otro: $\theta_1$ es el menor ángulo entre un vector de $W_1$ y uno de $W_2$, y los siguientes lo son entre vectores ortogonales a los anteriores.

**Teorema 5.6** (ángulos principales por la SVD). Los cosenos de los ángulos principales son los valores singulares de $Q_1^\top Q_2$: $\cos\theta_i=\sigma_i(Q_1^\top Q_2)$. No dependen de las bases elegidas.

**Demostración · [Teorema 5.6](https://aaramirez.github.io/mate-multivariante/05-componentes-multidimensionales.html#mv05-angulos).** Un vector unitario de $W_1$ es $Q_1a$ y uno de $W_2$ es $Q_2b$, con $\|a\|=\|b\|=1$. Su coseno es $a^\top(Q_1^\top Q_2)b$, y el máximo de esa expresión sobre $a$ y $b$ unitarios es el mayor valor singular de $M=Q_1^\top Q_2$, por la SVD $M=U\operatorname{diag}(s_i)V^\top$: se alcanza en $a=u_1$, $b=v_1$. Entonces $\cos\theta_1=s_1$. Para el siguiente, se pide $a\perp u_1$ y $b\perp v_1$, y el mismo argumento da $s_2$, y así hasta $s_k$. Si se cambia la base ($Q_i\to Q_iO_i$ con $O_i$ ortogonal), $M\to O_1^\top MO_2$, que tiene los mismos valores singulares. $\blacksquare$

∎

Los vectores $Q_1u_i$ y $Q_2v_i$ son los **vectores principales**: el par de direcciones, una en cada plano, que forman el ángulo $\theta_i$. En $\mathbb R^3$ dos planos siempre comparten una recta ($2+2-3=1$), así que $\theta_1=0$ y el otro ángulo es el que forman las normales. Si el segundo plano se obtiene del primero girando $a$ alrededor del eje $x$ y $b$ alrededor del eje $y$, sale $\cos\theta_2=\cos a\cos b$: con $a=40^\circ$ y $b=30^\circ$, $\cos\theta_2=0{,}6634$ y $\theta_2=48{,}44^\circ$. Los giros no se suman, y la distancia no es una suma de ángulos.

La **distancia geodésica** en la Grassmanniana es $\sqrt{\theta_1^2+\dots+\theta_k^2}$. Hay otras dos de uso común, más fáciles de calcular, que también salen de los ángulos: la **cordal** (*chordal*), $\|\sin\theta\|=\sqrt{\sum\sin^2\theta_i}=\|P_1-P_2\|_F/\sqrt2$, y la **espectral**, $\sin\theta_{\max}=\|P_1-P_2\|_2$. Con $P_i=Q_iQ_i^\top$ los proyectores:

$$
\|P_1-P_2\|_F^2=2k-2\|Q_1^\top Q_2\|_F^2=2\sum_i\sin^2\theta_i,\qquad \|P_1-P_2\|_2=\sin\theta_{\max}.\tag{5.2}
$$

La primera sale de $\operatorname{tr}P_1+\operatorname{tr}P_2-2\operatorname{tr}(P_1P_2)$, con $\operatorname{tr}(P_1P_2)=\operatorname{tr}(Q_1^\top Q_2Q_2^\top Q_1)=\|Q_1^\top Q_2\|_F^2=\sum\cos^2\theta_i$. Las tres distancias son equivalentes y casi coinciden en ángulos pequeños, salvo el factor $\sqrt2$ de la norma de Frobenius; el laboratorio las muestra juntas. Para planos de $\mathbb R^{15}$, la función `scipy.linalg.subspace_angles` hace el cálculo y entrega los ángulos de mayor a menor.

*Diagrama: **Ángulos principales en cuatro pasos.** Se toman bases ortonormales $Q_1$ y $Q_2$, se forma $Q_1^\top Q_2$, se calcula su SVD y sus valores singulares son los cosenos de los ángulos. Ejemplo en $\mathbb R^3$: giros de $40^\circ$ y $30^\circ$ dan $\theta=(0^\circ;\,48{,}44^\circ)$.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/05-componentes-multidimensionales.html#05-diagrama-8))

> **Laboratorio interactivo: Ángulos principales: gira dos planos en R³ y mira los ángulos principales entre ellos y su distancia en la Grassmanniana**
>
> Dos planos por el origen: el $1$ es horizontal y el $2$ lo giras con dos deslizadores ($a$ alrededor de $x$, $b$ alrededor de $y$). Se dibujan, con sus vectores principales, y se muestra $Q_1^\top Q_2$, sus valores singulares, los ángulos y las tres distancias (geodésica, cordal y espectral). Antes de revelar, predice el ángulo mayor con $a=40^\circ$ y $b=30^\circ$ (¿$70^\circ$? ¿menos?). Después pasa a $\mathbb R^4$ y mueve $\alpha$ y $\beta$: ¿qué ángulos principales salen? ¿Y si $a=0$ o $b=0$ en $\mathbb R^3$?
>
> Los ángulos principales entre dos planos con bases ortonormales Q₁ y Q₂ son los arcocosenos de los valores singulares de Q₁ᵀQ₂. En R³ dos planos siempre comparten una recta (θ₁ = 0) y el otro ángulo es el ángulo entre las normales; en R⁴ pueden no compartir ninguna dirección y tener dos ángulos distintos de cero.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/05-componentes-multidimensionales.html#05-lab-3

Ahora sí se puede medir la estabilidad. Se remuestrean $200$ veces las 60 ciudades (con reemplazo, semilla 2026), se recalculan los ejes de la matriz de correlaciones y se comparan con los originales con los ángulos principales. El **mayor ángulo principal entre el plano 1-2 original y el de la remuestra** tiene mediana $7{,}18^\circ$ y percentil 90 de $10{,}88^\circ$. El **eje 3 solo** se mueve más: mediana $11{,}66^\circ$ y percentil 90 de $19{,}07^\circ$ (y, en el peor caso, $48{,}7^\circ$, algo más de la mitad de un cuarto de vuelta). Los otros ejes sueltos se mueven menos: el eje 1, $5{,}78^\circ$ de mediana; el eje 2, $8{,}52^\circ$. Plano o eje no es lo que decide: el eje 1 solo se mueve menos que el plano. Lo decisivo es el hueco: los ejes 1 y 2 tienen huecos grandes ($5{,}16$ y $2{,}01$), y el eje 3 tiene un hueco chico ($\lambda_3-\lambda_4=0{,}70$). El laboratorio sintético y el trío del clima de la sección anterior muestran el caso extremo. La estabilidad de un eje o de un plano la dicta el hueco que lo separa del resto.

*Diagrama: **Cuánto se mueven el plano y el eje 3.** Ángulo con el original en 200 remuestras de las 60 ciudades. Plano de los ejes 1 y 2: mediana $7{,}18^\circ$, percentil 90 de $10{,}88^\circ$. Eje 3 solo: mediana $11{,}66^\circ$, percentil 90 de $19{,}07^\circ$.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/05-componentes-multidimensionales.html#05-diagrama-9))

### Práctica (en la terminal): Con scipy.linalg.subspace_angles, compara los planos principales de muestras bootstrap de las ciudades y mide cuánto se mueve cada eje

Vas a remuestrear las 60 ciudades 200 veces, recalcular los ejes de la matriz de correlaciones y medir el ángulo con los ejes originales, primero del plano 1-2 y luego de cada eje suelto. Trabaja en la carpeta `multivariante` del [cap. 1](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html), con el entorno activado (allí están `ciudades.py` y el entorno; si llegas directo, descarga el archivo con `curl`):

```
# Windows
cd $HOME\multivariante
.venv\Scripts\activate
pip install scipy matplotlib
curl.exe -O https://aaramirez.github.io/mate-multivariante/datos/ciudades.py

# macOS y Linux
cd ~/multivariante
source .venv/bin/activate
pip install scipy matplotlib
curl -O https://aaramirez.github.io/mate-multivariante/datos/ciudades.py
```

1. Guarda este programa como `subespacios.py` en la carpeta.

```
"""Estabilidad de los planos principales de las 60 ciudades con remuestras bootstrap y scipy.linalg.subspace_angles.
Uso: python subespacios.py   (en la carpeta multivariante, con el entorno activado)"""
import matplotlib.pyplot as plt
import numpy as np
from scipy.linalg import subspace_angles

from ciudades import ciudades, indicadores

df = ciudades()
X = df[indicadores()].to_numpy(float)
n, p = X.shape

def ejes(M):
    """Valores propios de la matriz de correlaciones de M (pesos 1/n) y sus vectores propios, de mayor a menor."""
    Z = (M - M.mean(0)) / M.std(0)
    w, V = np.linalg.eigh(Z.T @ Z / len(M))
    o = np.argsort(w)[::-1]
    return w[o], V[:, o]

w0, V0 = ejes(X)
print("valores propios:", np.round(w0[:5], 4))
print(f"huecos: λ1−λ2 = {w0[0]-w0[1]:.4f}   λ2−λ3 = {w0[1]-w0[2]:.4f}   λ3−λ4 = {w0[2]-w0[3]:.4f}")

# 200 remuestras de las 60 ciudades (con reemplazo), con la semilla del curso
rng = np.random.default_rng(2026)
plano, eje3, eje1, eje2 = [], [], [], []
for _ in range(200):
    idx = rng.integers(0, n, n)
    w, V = ejes(X[idx])
    plano.append(np.degrees(subspace_angles(V0[:, :2], V[:, :2])).max())   # mayor ángulo principal entre los planos 1-2
    eje1.append(np.degrees(subspace_angles(V0[:, :1], V[:, :1])).max())    # un eje es un subespacio de dimensión 1
    eje2.append(np.degrees(subspace_angles(V0[:, 1:2], V[:, 1:2])).max())
    eje3.append(np.degrees(subspace_angles(V0[:, 2:3], V[:, 2:3])).max())

for nombre, a in (("plano 1-2", plano), ("eje 1", eje1), ("eje 2", eje2), ("eje 3 solo", eje3)):
    a = np.array(a)
    print(f"{nombre:10s} mediana {np.median(a):6.2f}°   p90 {np.percentile(a, 90):6.2f}°   máximo {a.max():6.2f}°")

# Los ángulos principales de UNA remuestra: el plano 1-2 contra el 1-2 de la remuestra
idx = np.random.default_rng(2026).integers(0, n, n)
w, V = ejes(X[idx])
print("ángulos principales de la primera remuestra (plano 1-2):", np.round(np.degrees(subspace_angles(V0[:, :2], V[:, :2])), 2))

fig, ax = plt.subplots(1, 2, figsize=(9, 3.4), sharex=True)
ax[0].hist(plano, bins=np.arange(0, 50, 1.5), color="#1f9d6b")
ax[0].set_title("plano de los ejes 1 y 2")
ax[1].hist(eje3, bins=np.arange(0, 50, 1.5), color="#d9534f")
ax[1].set_title("eje 3 solo")
for a in ax:
    a.set_xlabel("ángulo con el original (grados)")
ax[0].set_ylabel("remuestras de 200")
plt.tight_layout()
plt.savefig("subespacios.png", dpi=120)
plt.show()
```

2. Ejecútalo:

```
python subespacios.py
```

**Qué observar:** que el plano 1-2 se mueve poco, con mediana $7{,}18^\circ$ y percentil 90 de $10{,}88^\circ$, mientras que el eje 3 solo se mueve más, con mediana $11{,}66^\circ$ y percentil 90 de $19{,}07^\circ$ (máximo $48{,}67^\circ$), porque su hueco con el eje 4 es de apenas $0{,}70$. Que los ejes 1 y 2, con huecos grandes, también son firmes ($5{,}78^\circ$ y $8{,}52^\circ$). Que la primera remuestra tiene dos ángulos principales entre el plano original y el nuevo, $10{,}72^\circ$ y $1{,}91^\circ$: el plano casi comparte un eje y se tuerce en el otro. Y que `subspace_angles` los entrega de mayor a menor. Se guarda `subespacios.png`.

## Cuando dos valores propios casi coinciden: el plano es estable, los ejes no

> **Imagínalo así.** Una peonza que gira sobre un eje bien definido vuelve a ese eje si se la empuja un poco. Una pelota, no: no tiene eje, y el menor empujón la hace rodar hacia otro lado. Si dos ejes de una nube tienen casi la misma inercia, la nube es una pelota en ese plano: el plano es lo único firme, y el eje que el cálculo escoja depende del ruido.

Ya se vio el caso extremo con sol y viaje. La pregunta general es cuánto se mueve el subespacio de los $k$ primeros ejes cuando la matriz cambia un poco, de $\Sigma$ a $\hat\Sigma=\Sigma+E$ (es lo que hace una muestra distinta). Para $2\times2$ se puede calcular exacto: si $\Sigma=\operatorname{diag}(\lambda_1,\lambda_2)$ y $E=\begin{pmatrix}0&\varepsilon\\\varepsilon&0\end{pmatrix}$, la fórmula de la sección 1 da que el eje mayor de $\hat\Sigma$ forma con el original el ángulo $\theta$ con

$$
\tan2\theta=\frac{2\varepsilon}{\lambda_1-\lambda_2}.\tag{5.3}
$$

El ángulo crece con el ruido $\varepsilon$ y **decrece con el hueco**: si el hueco es grande, $\theta\approx\varepsilon/(\lambda_1-\lambda_2)$; si el hueco tiende a cero, $\theta$ tiende a $45^\circ$ y el eje es arbitrario. En dimensión general vale lo mismo, con una constante.

**Teorema 5.7** (Davis y Kahan (variante de Yu, Wang y Samworth)). Sean $\Sigma$ y $\hat\Sigma=\Sigma+E$ simétricas de $p\times p$, y $V$ y $\hat V$ las matrices de sus $k$ primeros vectores propios. Si $\lambda_k>\lambda_{k+1}$, entonces

$$
\|\sin\Theta(\hat V,V)\|_F\le\frac{2\min\bigl(\sqrt k\,\|E\|_2,\ \|E\|_F\bigr)}{\lambda_k-\lambda_{k+1}},
$$

donde $\Theta$ es la matriz de ángulos principales entre los dos planos.

Se enuncia sin demostrar (se prueba con el teorema $\sin\Theta$ de Davis y Kahan, de 1970, o con la variante citada). Lo que importa es el denominador: el plano es estable cuando hay **hueco después del valor propio $k$**, aunque los valores propios de adentro, $\lambda_1,\dots,\lambda_k$, estén juntos. Dentro del plano los ejes pueden girar a gusto, y el plano no se entera; un eje, en cambio, necesita un hueco a ambos lados. Con las 60 ciudades, $\|E\|_2$ (la distancia de la matriz de una remuestra a la de las ciudades) tiene mediana $0{,}86$, y el hueco $\lambda_2-\lambda_3=2{,}01$; la cota resulta grande (mediana $1{,}21$, mientras que el $\|\sin\Theta\|_F$ observado tiene mediana $0{,}14$): no es una cota fina con 60 puntos, pero ordena bien. Un plano se mueve $7{,}18^\circ$ con un hueco de $2{,}01$; un eje, $11{,}66^\circ$ con uno de $0{,}70$.

Un ejemplo con un hueco extremo en las propias ciudades lo da el trío del clima: **temperatura, lluvia y sol**. Sus valores propios son $2{,}838$; $0{,}093$ y $0{,}069$. El primer eje (clima contra lluvia y sol) tiene un hueco de $2{,}745$ y se mueve en 200 remuestras una mediana de $0{,}17^\circ$. Los ejes 2 y 3 están separados por solo $0{,}024$: se mueven una mediana de $15{,}85^\circ$ y un percentil 90 de $44{,}97^\circ$, con un máximo de $89{,}07^\circ$, es decir, a veces se **intercambian**. Y el plano que generan juntos, que es el complemento del eje 1, se mueve una mediana de $0{,}17^\circ$. Los ejes bailan y el plano no.

*Diagrama: **El hueco manda.** Los primeros seis valores propios de $R$: el hueco $\lambda_2-\lambda_3=2{,}01$ da un plano estable (mediana $7{,}18^\circ$) y el hueco $\lambda_3-\lambda_4=0{,}70$ da un eje que se mueve más (mediana $11{,}66^\circ$). A la derecha, el teorema de Davis y Kahan en palabras: el ángulo se acota por la perturbación dividida por el hueco.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/05-componentes-multidimensionales.html#05-diagrama-10))

> **Laboratorio interactivo: Remuestrea una nube y mira cómo bailan los ejes cuando λ₂ ≈ λ₃ mientras el plano casi no se mueve**
>
> Se sortea una nube normal de $n$ puntos en $\mathbb R^3$ con valores propios $\lambda_1,\lambda_2,\lambda_3$ que tú eliges (semilla 2026), se remuestrea $200$ veces con reemplazo y se miden los ángulos de cada eje estimado con el original. Se dibujan las direcciones estimadas vistas desde el eje 1 y tres histogramas. Pulsa «$\lambda_2\approx\lambda_3$»: los ejes 2 y 3 se esparcen por todo el círculo, y el eje 1 (y con él el plano de los ejes 2 y 3) apenas se mueve. Pulsa «Los tres separados»: todos se calman. Sube $n$ de $30$ a $300$ con $\lambda_2\approx\lambda_3$: ¿se cierran los ejes? ¿A qué ritmo?
>
> Se sortea una nube de n puntos normal en R³ con esos valores propios (eje 1, 2 y 3 coordenados), se calculan sus ejes y se remuestrea 200 veces con reemplazo. En R³, el ángulo del plano de dos ejes es el del tercer eje: el plano de los ejes 2 y 3 (la normal es el eje 1), el de los ejes 1 y 3 y el de los ejes 1 y 2. Los deslizadores mueven los valores propios de la población (se mantiene λ₁ ≥ λ₂ ≥ λ₃).
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/05-componentes-multidimensionales.html#05-lab-2

Este resultado cambia el modo de leer un ACP. Si dos valores propios consecutivos son casi iguales, **no se interpreta cada eje**: se interpreta el plano que generan, sin rotarlo a un eje concreto; el análisis factorial del [cap. 6](https://aaramirez.github.io/mate-multivariante/06-analisis-factorial.html), que rota los ejes de un plano a gusto, se apoya en esta misma indeterminación. Y si el hueco que sigue al valor propio $k$ es chico, ni siquiera el plano de los $k$ ejes es firme: hay que escoger $k$ donde hay hueco, que es lo que el codo del cap. 4 busca a ojo.

> **En la práctica.** **Dónde vive el subespacio.** En una máquina de aprendizaje, las «componentes» de la clase PCA (*principal component analysis*) de scikit-learn se usan casi siempre como un todo: el plano de $k$ componentes que se proyecta y se alimenta a un modelo. Por eso, si dos componentes consecutivas tienen valores propios muy próximos, sus signos y mezclas cambian con la semilla y con el submuestreo sin que el modelo empeore: lo que se conserva es el subespacio. Medirlo con los ángulos principales (`scipy.linalg.subspace_angles`) es la forma limpia de comparar dos ajustes, dos conjuntos de datos o dos versiones del mismo modelo. Lo mismo vale para las incrustaciones de palabras y de nodos de una red: se comparan subespacios, no coordenadas.

## Ejercicios

**Ejercicio 5.1** ★☆☆. Una nube tiene $\Sigma=\begin{pmatrix}2&1\\1&2\end{pmatrix}$. Halla los ejes de su elipse de dispersión, los semiejes de la de $c=2$ y la fracción de inercia del eje mayor.

**Pista.** Los valores propios de $\begin{pmatrix}a&b\\b&a\end{pmatrix}$ son $a\pm b$, con vectores propios $(1,\pm1)/\sqrt2$.

**Solución.** Los valores propios son $3$ y $1$, con ejes en las direcciones $(1,1)/\sqrt2$ ($45^\circ$) y $(1,-1)/\sqrt2$. Los semiejes de la elipse de $c=2$ miden $2\sqrt3\approx3{,}46$ y $2$. El eje mayor retiene $3/(3+1)=75\,\%$ de la inercia.

**Ejercicio 5.2** ★☆☆. Una nube de $\mathbb R^4$ tiene valores propios $5$; $3$; $1$ y $0{,}5$. ¿Qué inercia retiene el mejor plano? ¿Y el mejor 3-plano? ¿Hay algún plano de vectores propios que retenga más que el plano 1-2?

**Pista.** Ky Fan: el mejor $k$-plano retiene $\lambda_1+\dots+\lambda_k$.

**Solución.** El mejor plano retiene $5+3=8$ de $9{,}5$, el $84{,}2\,\%$; el mejor 3-plano, $9$ de $9{,}5$ ($94{,}7\,\%$). Ninguno de los otros cinco planos generados por vectores propios puede superar a $8$ (el siguiente, el plano 1-3, retiene $6$), y ningún otro plano tampoco, por la desigualdad de Ky Fan.

**Ejercicio 5.3** ★★☆. En $G(2,4)$, con valores propios distintos, ¿cuántos puntos críticos tiene la inercia? ¿Cuántos son máximos, mínimos y puntos silla? ¿Qué dimensión tiene $G(2,4)$?

**Pista.** Cada punto crítico es un subconjunto $S$ de dos índices; es máximo si es $\{1,2\}$ y mínimo si es $\{3,4\}$. Usa los coeficientes de segundo orden $\lambda_j-\lambda_i$, con $i\in S$ y $j\notin S$.

**Solución.** Hay $\binom42=6$ puntos críticos, uno por cada subconjunto de dos índices. $\{1,2\}$ es el máximo (todos los $\lambda_j-\lambda_i$ son negativos) y $\{3,4\}$ el mínimo (todos positivos). Los otros cuatro, $\{1,3\}$, $\{1,4\}$, $\{2,3\}$ y $\{2,4\}$, tienen términos de los dos signos y son puntos silla. La dimensión es $k(p-k)=2\cdot2=4$, y la forma de segundo orden en cada punto tiene exactamente $4$ coeficientes $\lambda_j-\lambda_i$, uno por cada coordenada local.

**Ejercicio 5.4** ★★☆. En $\mathbb R^4$, sean $W_1=\operatorname{span}(e_1,e_2)$ y $W_2=\operatorname{span}(\cos\alpha\,e_1+\sin\alpha\,e_3,\ \cos\beta\,e_2+\sin\beta\,e_4)$ con $\alpha=60^\circ$ y $\beta=20^\circ$. Calcula $Q_1^\top Q_2$, los ángulos principales y las tres distancias de [(5.2)](https://aaramirez.github.io/mate-multivariante/05-componentes-multidimensionales.html#eq:mv05-distancias).

**Pista.** $Q_1^\top Q_2$ ya es diagonal.

**Solución.** $Q_1^\top Q_2=\operatorname{diag}(\cos60^\circ,\cos20^\circ)=\operatorname{diag}(0{,}5;\,0{,}9397)$, así que los ángulos principales son $\theta_1=20^\circ$ y $\theta_2=60^\circ$. La distancia geodésica es $\sqrt{20^2+60^2}=63{,}2^\circ=1{,}104$ rad. La cordal es $\sqrt{\sin^220^\circ+\sin^260^\circ}=\sqrt{0{,}117+0{,}75}=0{,}931$ y la espectral, $\sin60^\circ=0{,}866$.

**Ejercicio 5.5** ★★☆. Prueba que dos planos distintos de $\mathbb R^3$ tienen $\theta_1=0$ y que $\theta_2$ es el ángulo entre sus normales.

**Pista.** Dos planos de dimensión $2$ en un espacio de dimensión $3$ se cortan en una recta. Los vectores principales restantes son perpendiculares a esa recta.

**Solución.** Como $\dim(W_1\cap W_2)\ge2+2-3=1$, hay un vector unitario $w$ en los dos planos: su coseno consigo mismo es $1$ y $\theta_1=0$. Los vectores principales restantes son unitarios, perpendiculares a $w$ dentro de cada plano; viven, por tanto, en el plano $w^\perp$, que contiene a las dos normales $n_1$ y $n_2$ (ambas perpendiculares a $w$). En $w^\perp$ el vector de cada plano es la normal girada $90^\circ$, y girar los dos con el mismo giro no cambia el ángulo entre ellos: $\theta_2$ es el ángulo entre $n_1$ y $n_2$.

**Ejercicio 5.6** ★★☆. En $G(1,3)$ con $\Sigma=\operatorname{diag}(5,3,1)$, calcula la inercia en los tres puntos críticos y los coeficientes de segundo orden en el eje 2. ¿Qué tipo de punto crítico es?

**Pista.** Usa $\lambda_j-\lambda_i$ con $i=2$ y $j\in\{1,3\}$.

**Solución.** Las inercias son $5$, $3$ y $1$ en los ejes 1, 2 y 3. En el eje 2 los coeficientes de segundo orden son $\lambda_1-\lambda_2=2$ y $\lambda_3-\lambda_2=-2$: una dirección sube (hacia el eje 1) y otra baja (hacia el 3), así que es un punto silla.

**Ejercicio 5.7** ★★★. Si $\lambda_1=\lambda_2>\lambda_3$ en $\mathbb R^3$, describe los máximos de la inercia en $G(1,3)$ y en $G(2,3)$. Explica por qué una remuestra puede mover el eje 1 estimado muy lejos del original y el plano 1-2 no.

**Pista.** Con $\lambda_1=\lambda_2$ la inercia de una recta es $\lambda_1(u_1^2+u_2^2)+\lambda_3u_3^2$. Usa el hueco $\lambda_2-\lambda_3$ y la ecuación [(5.3)](https://aaramirez.github.io/mate-multivariante/05-componentes-multidimensionales.html#eq:mv05-dos).

**Solución.** En $G(1,3)$, $\mathcal I(u)=\lambda_1(1-u_3^2)+\lambda_3u_3^2$ es máxima ($=\lambda_1$) para $u_3=0$: todas las rectas del plano $\operatorname{span}(e_1,e_2)$, una circunferencia de máximos. En $G(2,3)$, el máximo es el plano $\operatorname{span}(e_1,e_2)$, un único punto, con coeficiente de curvatura $\lambda_2-\lambda_3>0$. Una perturbación de tamaño $\varepsilon$ gira el eje 1 hasta $45^\circ$ en el plano, porque en él el hueco es $\lambda_1-\lambda_2=0$ ([(5.3)](https://aaramirez.github.io/mate-multivariante/05-componentes-multidimensionales.html#eq:mv05-dos)), mientras que el plano solo se inclina un ángulo del orden de $\varepsilon/(\lambda_2-\lambda_3)$.

## Con la IA

### Prompt para la IA: Revisa la estabilidad de mi proyección

```
Te paso los valores propios de la matriz de correlaciones de mi tabla (por ejemplo, los 6 primeros) y el número de componentes $k$ que quiero conservar. Dime, en este orden: 1) cuál es el hueco $\lambda_k-\lambda_{k+1}$ y qué dice, con el teorema de Davis y Kahan, de la estabilidad del plano de los $k$ primeros ejes; 2) qué ejes sueltos son inestables porque sus valores propios vecinos están cerca, y por qué no debo interpretarlos por separado; 3) un código con `scipy.linalg.subspace_angles` y remuestras *bootstrap* para medir esa estabilidad en mis datos; y 4) cómo debo elegir $k$ para que el plano sea estable.
```

## La idea clave

El ACP es la solución de un problema de optimización sobre un espacio de subespacios: entre todos los $k$-planos de $\mathbb R^p$, el que retiene más inercia es el de los $k$ primeros ejes, y la desigualdad de Ky Fan lo prueba de una vez. Ese espacio de planos es la variedad de Grassmann, de dimensión $k(p-k)$, y la inercia es una función suya cuyos puntos críticos son los subespacios invariantes por $\Sigma$, con un coeficiente de curvatura en el máximo de al menos $\lambda_k-\lambda_{k+1}$. Los ángulos principales miden la distancia entre dos planos con la SVD de $Q_1^\top Q_2$. Con las ciudades, el plano 1-2 retiene el $78{,}34\,\%$ y se mueve $7{,}18^\circ$ (mediana) entre remuestras; el eje 3, $11{,}66^\circ$, porque su hueco es de $0{,}70$. Cuando dos valores propios casi coinciden, los ejes son arbitrarios y el plano que generan es lo único firme.

*Lo que el ACP estima con firmeza es un subespacio, no cada eje por separado.*

## Pruébate

### Pruébate

- **¿Qué retiene el mejor $k$-plano y por qué?**
  Respuesta: La suma de los $k$ valores propios mayores; es la desigualdad de Ky Fan, que acota $\operatorname{tr}(P\Sigma)$ para todos los proyectores de rango $k$.
- **¿Cuál es la dimensión de $G(k,p)$?**
  Respuesta: $k(p-k)$. Por ejemplo, $G(2,15)$ tiene $26$ dimensiones.
- **¿Cómo son los puntos críticos de la inercia sobre la Grassmanniana?**
  Respuesta: Son los subespacios invariantes por $\Sigma$, generados por $k$ vectores propios; el de los $k$ primeros es el máximo y el de los $k$ últimos, el mínimo.
- **¿Cómo se calculan los ángulos principales entre dos planos?**
  Respuesta: Con la SVD de $Q_1^\top Q_2$, con bases ortonormales: sus valores singulares son los cosenos de los ángulos.
- **¿De qué depende que un plano principal sea estable?**
  Respuesta: Del hueco $\lambda_k-\lambda_{k+1}$ tras el último valor propio incluido (teorema de Davis y Kahan), no de los huecos de adentro.
- **¿Qué pasa con los ejes cuando $\lambda_2\approx\lambda_3$?**
  Respuesta: Quedan casi indeterminados y cambian con cada muestra, aunque el plano que generan siga firme.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Cómo se mide la curvatura de la Grassmanniana y cómo se promedian subespacios (promedio de Karcher)?
   Pista: busca «Grassmann manifold curvature Karcher mean subspaces».
2. ¿Cómo se estima la dimensión $k$ cuando el hueco no es claro, y qué dice la teoría de matrices aleatorias sobre el espectro de la covarianza muestral?
   Pista: busca «Marchenko-Pastur sample covariance eigenvalues gap spiked model».
3. ¿Qué es el ACP disperso y por qué obliga a elegir ejes concretos, y no solo un subespacio?
   Pista: busca «sparse PCA Zou Hastie Tibshirani subspace».
4. ¿Qué es el análisis procrusteano y cómo se alinean las componentes de dos años antes de compararlas?
   Pista: busca «Procrustes analysis rotation alignment orthogonal Procrustes problem».
5. ¿Qué relación hay entre los ángulos principales entre dos conjuntos de variables y la correlación canónica?
   Pista: busca «canonical correlations principal angles Björck Golub».

## Para saber más

### Para saber más

- [Grassmannian](https://en.wikipedia.org/wiki/Grassmannian) · la variedad de los k-planos: definición, dimensión y cartas, en inglés
- [Angles between flats](https://en.wikipedia.org/wiki/Angles_between_flats) · ángulos principales entre subespacios y su cálculo por la SVD, en inglés
- [Davis-Kahan theorem](https://en.wikipedia.org/wiki/Davis%E2%80%93Kahan_theorem) · cómo se mueve un subespacio propio al perturbar la matriz, en inglés
- [Principal component analysis](https://en.wikipedia.org/wiki/Principal_component_analysis) · el método y sus versiones, en inglés
- [Bootstrapping](https://en.wikipedia.org/wiki/Bootstrapping_%28statistics%29) · el remuestreo con reemplazo de la práctica, en inglés
- [scipy.linalg.subspace_angles](https://docs.scipy.org/doc/scipy/reference/generated/scipy.linalg.subspace_angles.html) · la función de la práctica
