---
titulo: "El modelo de análisis factorial"
curso: "Análisis multivariante"
posicion: "Capítulo 06 de 11"
url: https://aaramirez.github.io/mate-multivariante/06-analisis-factorial.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# El modelo de análisis factorial

*El análisis de componentes principales resume las quince columnas; el análisis factorial **supone una historia**: que detrás de los indicadores hay unas pocas causas que no se miden (el desarrollo, el clima), y que cada indicador es esas causas mezcladas más un ruido que solo es suyo. Con las 60 ciudades, tres factores explican el $80\,\%$ de la varianza, y la ciclovía casi no se deja explicar: su unicidad es $0{,}916$. Este capítulo plantea el modelo, demuestra que $\Sigma=LL^\top+\Psi$ y que las cargas solo existen salvo una rotación, estima los factores por dos caminos y compara el resultado con el del ACP.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-multivariante/06-analisis-factorial.html.

El material de Matemática está en proceso de curado: puede tener errores.

El análisis de componentes principales (ACP, *principal component analysis*) del [cap. 4](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html) **describe**: gira la nube de ciudades hacia los ejes de mayor inercia y no supone nada sobre cómo se produjeron los datos. El **análisis factorial** (*factor analysis*) **modela**. Propone que los quince indicadores están correlacionados porque comparten unas pocas causas ocultas, los **factores** (*factors*), y que lo que cada indicador tiene de propio, su **error específico**, no se comparte con nadie. Charles Spearman lo planteó en 1904 con una sola causa para las notas escolares; Louis Thurstone lo extendió a varios factores en los años treinta.

Se mantienen las convenciones del curso: los indicadores se centran y se reducen ($Z$, pesos $1/n$) y $R=Z^\top Z/n$ es la matriz de correlaciones de $15\times15$. La descomposición en valores singulares (SVD, *singular value decomposition*) y la tripleta $(X,M,D)$ son del [cap. 2](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html).

## El modelo: variables = cargas × factores + error específico

> **Imagínalo así.** Las notas de un estudiante en quince materias se parecen porque dependen de unas pocas capacidades (razonar, memorizar, expresarse), pero cada nota lleva además un poco de azar y de gusto por esa materia. El análisis factorial intenta hallar las capacidades **sin haberlas medido** y deja el azar de cada nota fuera.

Para una ciudad, el vector $z$ de sus 15 indicadores estandarizados se escribe como mezcla de $k$ factores comunes más un error:

$$
z=L f+e,\qquad z_j=\sum_{m=1}^{k}\ell_{jm}f_m+e_j,\tag{6.1}
$$

donde $L$ es la matriz de $15\times k$ de **cargas** (*loadings*), $f$ el vector de factores y $e$ el de errores. Se suponen tres cosas: los factores tienen media 0 y varianza 1 y no están correlacionados ($\operatorname{Var}f=I$); los errores tienen media 0 y son independientes entre sí, con $\operatorname{Var}e=\Psi=\operatorname{diag}(\psi_1,\dots,\psi_{15})$; y factores y errores no están correlacionados. El modelo no se observa: $f$ nunca se mide.

*Diagrama: **El modelo como diagrama de rutas** (*path diagram*). Tres factores (óvalos) apuntan a los indicadores (cajas) con sus cargas; cada indicador recibe además un error propio (círculo punteado) de varianza $\psi$. Trazo grueso, carga principal; punteado, secundaria. La ciclovía no recibe de nadie: casi todo en ella es error específico.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/06-analisis-factorial.html#06-diagrama-1))

**Proposición 6.1** (la matriz de correlaciones del modelo). Bajo el modelo [(6.1)](https://aaramirez.github.io/mate-multivariante/06-analisis-factorial.html#eq:mv06-modelo), la matriz de covarianzas de $z$ es

$$
\Sigma=L\,L^\top+\Psi,\tag{6.2}
$$

y la varianza de cada indicador se parte en $\sigma_{jj}=h_j^2+\psi_j$, con $h_j^2=\sum_m\ell_{jm}^2$.

**Demostración · [Proposición 6.1](https://aaramirez.github.io/mate-multivariante/06-analisis-factorial.html#mv06-prop-sigma).** Como $z=L f+e$ y $f,e$ tienen media 0, $\Sigma=E(zz^\top)=L E(ff^\top)L^\top+L E(fe^\top)+E(ef^\top)L^\top+E(ee^\top)$. Los términos cruzados valen 0 porque $f$ y $e$ no están correlacionados; $E(ff^\top)=I$ y $E(ee^\top)=\Psi$. Queda $LL^\top+\Psi$. La entrada $(j,j)$ es $\sum_m\ell_{jm}^2+\psi_j$. $\blacksquare$

∎

Con indicadores estandarizados, $\Sigma$ es la matriz de correlaciones y $h_j^2+\psi_j=1$. La entrada $(j,l)$ fuera de la diagonal, $\sum_m\ell_{jm}\ell_{lm}$, dice que **dos indicadores se correlacionan solo por lo que comparten** en los factores: el error de cada uno no aporta. Eso distingue al modelo del ACP, que reparte también la parte propia.

**Ejemplo 6.2**. **Tres indicadores y un factor.** Con un solo factor, $r_{jl}=\ell_j\ell_l$. Con tres indicadores hay tres ecuaciones y tres cargas, y se despejan: $\ell_1^2=r_{12}r_{13}/r_{23}$ y las análogas. Para ingreso, alquiler y canasta, las correlaciones son $r=0{,}858$ (ingreso–alquiler), $0{,}855$ (ingreso–canasta) y $0{,}881$ (alquiler–canasta), y salen $\ell^2=0{,}833$; $0{,}883$ y $0{,}879$: cargas $0{,}913$; $0{,}940$ y $0{,}937$. Es el argumento de Spearman de 1904. Con tres indicadores el modelo no tiene nada que probar (ajusta exacto); con más, sí: $p$ indicadores dan $p(p-1)/2$ correlaciones distintas y el modelo gasta solo $pk$ cargas.

*Diagrama: **$R$ como parte común más parte propia.** La matriz de $15\times15$ se aproxima por $LL^\top$ (de rango $k$) más una diagonal $\Psi$. Con los datos reales sobra un residuo: su promedio cuadrático fuera de la diagonal es $0{,}042$ y su mayor valor absoluto es $0{,}336$, entre viaje y ciclovía.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/06-analisis-factorial.html#06-diagrama-4))

## Comunalidades y unicidades

> **Imagínalo así.** El sueldo de cada persona de una oficina se parte en lo que depende del cargo (compartido con quien tiene el mismo cargo) y lo que es suyo (antigüedad, negociación). La primera parte es la **comunalidad**, la segunda la **unicidad**; solo la primera genera parecidos entre compañeros.

La **comunalidad** (*communality*) $h_j^2$ es la fracción de la varianza del indicador que explican los factores; la **unicidad** (*uniqueness*) $\psi_j=1-h_j^2$ es la que queda. Con tres factores de máxima verosimilitud y rotación varimax, las comunalidades de las ciudades son altas casi siempre ($0{,}90$ a $0{,}94$ en sol, temperatura, informalidad, alquiler y canasta) y bajan en el pasaje ($0{,}71$) y el viaje ($0{,}57$). La **ciclovía** tiene $h^2=0{,}084$: sus cargas son $(0{,}228;\ 0{,}010;\ -0{,}177)$ y $\psi=0{,}916$. En conjunto los factores explican $12{,}02$ de las $15$ unidades de varianza, el $80{,}1\,\%$.

*Diagrama: **Comunalidad y unicidad de cada indicador.** Cada barra mide 1 y se parte en lo que explican los tres factores (azul) y lo que es propio (naranja). Casi todos pasan de $0{,}7$; el viaje llega a $0{,}57$ y la ciclovía solo a $0{,}08$.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/06-analisis-factorial.html#06-diagrama-3))

Una unicidad alta no es un defecto del indicador: dice que el modelo **no lo reconoce** como parte de las causas comunes. La ciclovía por habitante depende, en las 60 ciudades, de decisiones locales (en Las Torres es de $54{,}8$ contra una media de $12{,}05$) que no siguen ni el desarrollo ni el clima. Conviene mirar las comunalidades antes de nombrar los factores: un factor cargado solo por indicadores de comunalidad baja es frágil.

## La indeterminación por rotación

> **Imagínalo así.** Describir la posición de una ciudad con «norte y este» o con «noroeste y noreste» es describir lo mismo en ejes distintos: ninguna descripción es más verdadera, y quien elige los ejes decide cómo se lee el mapa.

Las cargas no están determinadas por la matriz $R$. Si $Q$ es una matriz ortogonal de $k\times k$ ($QQ^\top=I$), se pueden cambiar las cargas $L$ por $L Q$ y los factores $f$ por $Q^\top f$, y el modelo sigue siendo el mismo.

**Proposición 6.3** (indeterminación por rotación). Si $L$ y $\Psi$ cumplen $\Sigma=LL^\top+\Psi$ y $Q$ es ortogonal, entonces $L^*=L Q$ cumple

$$
L^*L^{*\top}+\Psi=\Sigma,\tag{6.3}
$$

y $z=L^*f^*+e$ con $f^*=Q^\top f$ cumple los mismos supuestos. Las comunalidades y las unicidades no cambian.

**Demostración · [Proposición 6.3](https://aaramirez.github.io/mate-multivariante/06-analisis-factorial.html#mv06-prop-rotacion).** $L^*L^{*\top}=L QQ^\top L^\top=LL^\top$, de modo que sumando $\Psi$ se recupera $\Sigma$. Además $L^*f^*=L QQ^\top f=L f$, y $\operatorname{Var}f^*=Q^\top Q=I$, con $f^*$ no correlacionado con $e$. La comunalidad es la entrada diagonal de $L^*L^{*\top}$, igual a la de $LL^\top$. $\blacksquare$

∎

Por eso el ajuste es el mismo para todo giro: con $k=3$ la matriz reproducida difiere en $1{,}6\times10^{-15}$ antes y después de rotar. No existe «la» solución: fijados $k$ y $\Psi$, las cargas quedan determinadas **salvo una rotación**, una familia con $k(k-1)/2$ grados de libertad. Hay que fijarlos con una regla (sección 5), y esa regla es una elección de quien analiza, no un hecho de los datos.

*Diagrama: **Los puntos no se mueven, los ejes sí.** Las cargas de dos factores de los 15 indicadores y dos pares de ejes: los originales (gris) y los girados $22{,}8^\circ$ (azul). Con cualquier giro ortogonal, $LL^\top+\Psi$ es exactamente la misma matriz.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/06-analisis-factorial.html#06-diagrama-5))

> **Laboratorio interactivo: La indeterminación por rotación: rota las cargas y comprueba que la matriz reconstruida no cambia**
>
> Las cargas de dos factores de las 60 ciudades se giran con una matriz ortogonal: los mapas de $LL^\top+\Psi$ antes y después son iguales y su diferencia es del orden de $10^{-16}$. Antes de girar 40° apuestas si cambia. Una segunda perilla deforma las cargas con una matriz no ortogonal, y entonces sí cambia el modelo y su ajuste a $R$. ¿Qué giro deja el mismo ajuste y cuál lo empeora?
>
> Giras las cargas con una matriz ortogonal Q (el factor de la izquierda es el giro). Los tres mapas son LL′ + Ψ original, LQ(LQ)′ + Ψ y su diferencia con una escala fija de ±0,05. La segunda perilla multiplica L por una matriz triangular que no es ortogonal: aquí sí cambia lo que el modelo reproduce.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/06-analisis-factorial.html#06-lab-3

## Estimación: factores principales y máxima verosimilitud

El modelo tiene incógnitas $L$ y $\Psi$, y la matriz $R$ es el dato. Dos caminos clásicos las estiman.

**Factores principales iterados** (*principal factors*). Si se conocieran las comunalidades, bastaría diagonalizar la matriz **reducida** $R-\Psi$, que tiene $h_j^2$ en la diagonal y es de rango $k$ en el modelo. Como no se conocen, se parte de una estimación (por ejemplo $h_j^2=1-1/(R^{-1})_{jj}$, el cuadrado de la correlación múltiple de $j$ con los demás), se diagonaliza, se toman las cargas $u_m\sqrt{\lambda_m}$ de los $k$ mayores valores propios, se recalculan las comunalidades $h_j^2=\sum_m\ell_{jm}^2$ y se repite hasta que dejan de cambiar. Con las ciudades y $k=2$, el máximo cambio baja de $0{,}096$ a menos de $10^{-6}$ en $18$ iteraciones, y la comunalidad de la ciclovía pasa de $0{,}543$ a $0{,}037$.

*Diagrama: **Factores principales paso a paso.** El ciclo (izquierda) y la caída del máximo cambio de las comunalidades con $k=2$ (derecha). Con $k=3$ el método no converge limpiamente: el viaje supera $1$ en la iteración 12, un **caso de Heywood** (una unicidad negativa, imposible).* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/06-analisis-factorial.html#06-diagrama-6))

**Máxima verosimilitud** (*maximum likelihood*). Si los datos son normales, $\Sigma=LL^\top+\Psi$ define una verosimilitud, y se escogen $L$ y $\Psi$ que minimizan la discrepancia $\log\det\Sigma+\operatorname{tr}(\Sigma^{-1}R)-\log\det R-p$. Es lo que hacen `FactorAnalysis` en `scikit-learn` y `factanal` en R, y permite **una prueba del número de factores**: la hipótesis «$k$ factores bastan» tiene $\bigl((p-k)^2-(p+k)\bigr)/2$ grados de libertad. Con las ciudades:

| factores $k$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| $\chi^2$ | 502,5 | 172,8 | 109,0 | 74,7 | 36,7 |
| grados de libertad | 90 | 76 | 63 | 51 | 40 |
| valor $p$ | $10^{-58}$ | $2\times10^{-9}$ | $0{,}0003$ | $0{,}017$ | $0{,}62$ |

Una propiedad que el ACP no tiene: la solución de máxima verosimilitud es **invariante por cambios de escala**. Si los indicadores se multiplican por $D=\operatorname{diag}(d_j)$, la nueva matriz de covarianzas $D\Sigma D=(DL)(DL)^\top+D\Psi D$ es el mismo modelo con cargas $DL$ y unicidades $D\Psi D$, y la verosimilitud no cambia. Por eso el análisis factorial se puede hacer sobre covarianzas o correlaciones sin que la lluvia en milímetros domine (ejercicio 6 del cap. 4).

Con $n=60$, la prueba rechaza hasta cuatro factores: pide que el modelo reproduzca **toda** la estructura de correlaciones, y las ciudades tienen indicadores rebeldes (la ciclovía, el viaje). Hay que mirar el $\chi^2$ junto con la interpretación: de 1 a 3 factores el estadístico cae mucho, y de 3 a 5 poco. El tercer factor explica solo el $4{,}3\,\%$ de la varianza (viaje $0{,}50$, alquiler $0{,}34$): se conserva porque es nombrable y no porque la prueba lo pida.

> **Laboratorio interactivo: Factores principales paso a paso: mira cada iteración reemplazar la diagonal de $R$ por las comunalidades hasta converger**
>
> Cada botón da una iteración: se pone en la diagonal la comunalidad actual, se diagonaliza, se toman los $k$ mayores y se recalculan las comunalidades. Eliges $k$ y desde dónde partir. Mira cuántos pasos hacen falta, qué pasa con la ciclovía y el viaje y qué ocurre con $k=3$, donde aparece una comunalidad mayor que 1 que puedes limitar a mano.
>
> Cada paso pone las comunalidades en la diagonal de R, diagonaliza esa matriz reducida, se queda con los k mayores valores propios y recalcula las comunalidades con las cargas. Se repite hasta que dejan de cambiar. Con k = 3 y la partida usual, la comunalidad de viaje pasa de 1 hacia la iteración 12: un caso de Heywood. Prueba a limitarla.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/06-analisis-factorial.html#06-lab-4

## Rotaciones varimax y oblicuas

Como el ajuste no cambia, se elige el giro que facilite la lectura. Thurstone propuso la **estructura simple** (*simple structure*): que cada indicador cargue mucho en un factor y casi nada en los demás. Kaiser (1958) la volvió un criterio numérico, el **varimax**: sobre las cargas se busca el giro ortogonal que maximice

$$
V(L)=\sum_{m=1}^{k}\left[\frac1p\sum_{j}\ell_{jm}^4-\Bigl(\frac1p\sum_{j}\ell_{jm}^2\Bigr)^2\right],\tag{6.4}
$$

la suma, por factor, de la **varianza de los cuadrados** de las cargas. Una columna con cargas cercanas a 0 o a 1 tiene cuadrados muy dispersos, y esa es la estructura simple. No hay fórmula cerrada para $k>2$: se resuelve girando de a pares de factores o con una SVD iterada. Con dos factores $V$ sube de $0{,}158$ sin rotar a $0{,}247$ con un giro de $22{,}8^\circ$, y con tres factores de $0{,}185$ a $0{,}253$.

*Diagrama: **El varimax paso a paso.** Se parte de las cargas sin rotar, se gira cada par de factores el ángulo que más sube $V$ y se repite mientras $V$ siga subiendo. A la derecha, $V$ con tres factores al terminar cada vuelta: casi todo el avance ocurre en la primera.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/06-analisis-factorial.html#06-diagrama-11))

*Diagrama: **El criterio varimax según el giro.** A la izquierda, $V$ en función del ángulo con dos factores: máximo a $22{,}8^\circ$, y se repite cada $90^\circ$. A la derecha, las cargas después de girar: casi todos los indicadores quedan cerca de un solo eje.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/06-analisis-factorial.html#06-diagrama-7))

> **Laboratorio interactivo: Gira los ejes factoriales a mano y mira cómo varimax busca que cada indicador cargue en un solo factor**
>
> Dos factores de las 60 ciudades: cada punto es un indicador con sus cargas sin rotar y tú giras los dos ejes con el deslizador. El criterio $V$ se dibuja a la derecha y se cuenta cuántos indicadores cargan a la vez en los dos factores. Apuesta primero un ángulo y compáralo con el botón «Rotar a varimax». Observa que la comunalidad total no cambia.
>
> Cada punto es un indicador con sus cargas sin rotar (factor 1 horizontal, factor 2 vertical); las dos rectas son los ejes factoriales ya girados. La carga de un indicador en un factor es su proyección sobre ese eje. Con «Apuesto» te pregunta el ángulo antes de mostrarlo. Toca o pasa el ratón por un punto para ver su nombre.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/06-analisis-factorial.html#06-lab-1

Con tres factores el resultado es legible: el **factor 1** es el desarrollo (alquiler $0{,}90$, canasta $0{,}94$, médicos $0{,}94$, ingreso $0{,}95$; informalidad $-0{,}92$, desempleo $-0{,}89$), el **factor 2** es el clima (temperatura $0{,}96$, sol $0{,}97$, lluvia $-0{,}95$) y el **factor 3**, débil, mezcla el viaje ($0{,}50$) con el alquiler ($0{,}34$). Explican $8{,}07$; $3{,}31$ y $0{,}65$ de las $15$ unidades.

*Diagrama: **Las cargas varimax de las 60 ciudades.** El mapa de calor de $15\times3$ muestra la estructura simple: bloques por factor, y la ciclovía casi sin color. A la derecha, la varianza de cada factor.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/06-analisis-factorial.html#06-diagrama-8))

**Nombrar los factores.** Se leen las cargas mayores de $0{,}3$ o $0{,}4$ en valor absoluto y se busca lo que tienen en común. Funciona cuando hay bloques claros, como aquí. Pero el nombre es una **hipótesis**: «desarrollo» no se mide, se infiere de que ocho indicadores se mueven juntos. Y las cargas dependen de la muestra: con otras 60 ciudades, el tercer factor podría no aparecer.

**La rotación depende del programa.** El varimax de `scikit-learn` no normaliza las filas; R lo hace con la **normalización de Kaiser** (*Kaiser normalization*; divide cada fila por su comunalidad antes de girar). Con un tercer factor débil los resultados difieren: R reparte el desarrollo en dos factores ($5{,}62$ y $3{,}06$ de varianza) y `scikit-learn` deja uno solo ($8{,}07$). Lo que **no** cambia son las comunalidades y las unicidades. Con `varimax(..., normalize = FALSE)` R reproduce el de Python.

Las rotaciones **oblicuas** (*oblique*, como *quartimin* u *oblimin*) sueltan la condición $\operatorname{Var}f=I$ y dejan que los factores se correlacionen con una matriz $\Phi$; el modelo pasa a ser $\Sigma=P\Phi P^\top+\Psi$, con $P$ las cargas del **patrón**. Se justifican si es razonable que las causas se relacionen (el desarrollo y la educación). Con los dos factores de las ciudades, la oblicua deja los ejes a $83^\circ$ ($|\varphi|=0{,}13$) y baja el criterio de simplicidad $\sum_jp_{j1}^2p_{j2}^2$ de $0{,}377$ a $0{,}323$: casi nada, porque el desarrollo y el clima son casi independientes.

*Diagrama: **Ortogonal frente a oblicua.** Los mismos puntos y dos juegos de ejes: a $90^\circ$ (varimax) y a $83^\circ$ (quartimin). Con ejes oblicuos, las cargas del patrón y las de la estructura dejan de coincidir.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/06-analisis-factorial.html#06-diagrama-10))

> **Laboratorio interactivo: Varimax contra una rotación oblicua: deja que los factores se correlacionen y mira si la estructura de las cargas se simplifica**
>
> Cada eje factorial se mueve por separado. Cuando no forman $90^\circ$ los factores quedan correlacionados, con $\varphi$ igual al coseno del ángulo. Las barras son las cargas del patrón y se cuenta cuántos indicadores cargan en los dos. Compara los botones «Varimax» y «Oblicua» y decide si valió la pena perder la ortogonalidad.
>
> Cada eje se mueve por separado: cuando no forman 90° los factores quedan correlacionados (su correlación es el coseno del ángulo entre ellos). Las barras son las cargas del patrón: los coeficientes con que cada factor, combinados, arman al indicador. Busca el reparto con más barras casi vacías (estructura simple).
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/06-analisis-factorial.html#06-lab-5

## ACP frente a análisis factorial: describir o modelar

*Diagrama: **Dos esquemas.** En el ACP la componente es una **combinación** de los indicadores y reparte toda la varianza (diagonal de 1). En el análisis factorial el indicador es una combinación de **factores** más error, y solo se explica lo que se comparte.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/06-analisis-factorial.html#06-diagrama-2))

Los dos métodos diagonalizan una matriz parecida, y por eso se confunden, pero responden preguntas distintas. El ACP diagonaliza $R$ (unos en la diagonal) y busca resumir **toda** la varianza; el análisis factorial diagonaliza, en esencia, $R-\Psi$ (comunalidades) y busca explicar **solo las correlaciones**. Cuando las unicidades son parecidas, dan casi lo mismo; cuando difieren, no.

**Proposición 6.4** (por qué las cargas del ACP y del AF difieren). Sea el modelo de un factor, $R=\ell\ell^\top+\Psi$, y $\mu$ el mayor valor propio de $R$ con vector propio $u$. (a) Si $\Psi=\psi I$, $u\propto\ell$: las dos soluciones tienen la misma dirección. (b) En general,

$$
u_j\;\propto\;\frac{\ell_j}{\mu-\psi_j},\tag{6.5}
$$

de modo que la componente principal **infla** el peso de los indicadores de mayor unicidad.

**Demostración · [Proposición 6.4](https://aaramirez.github.io/mate-multivariante/06-analisis-factorial.html#mv06-prop-acpaf).** De $Ru=\mu u$: $\ell(\ell^\top u)+\Psi u=\mu u$, es decir, $(\mu I-\Psi)u=(\ell^\top u)\,\ell$. Aquí $\mu>\max_j\psi_j$: el mayor valor propio de una matriz simétrica es al menos cada una de sus entradas diagonales, así que $\mu\ge R_{jj}=\ell_j^2+\psi_j>\psi_j$ para todo $j$, porque se supone $\ell_j\ne0$ (un indicador sin carga no pertenece al factor). Entonces $\mu I-\Psi$ es invertible y $u=(\ell^\top u)(\mu I-\Psi)^{-1}\ell$, que es [(6.5)](https://aaramirez.github.io/mate-multivariante/06-analisis-factorial.html#eq:mv06-acpaf) componente a componente. Además $\ell^\top u\ne0$: si fuera $0$, saldría $(\mu I-\Psi)u=0$ y $u=0$, que no es un vector propio. En (a) el denominador es el mismo para todo $j$ y $u\propto\ell$. $\blacksquare$

∎

El juguete del laboratorio lo muestra: cuatro indicadores con carga $0{,}9$ y un quinto con carga $\sqrt{1-\psi_5}$. Si $\psi_5=0{,}9$ (carga verdadera $0{,}316$), el análisis factorial la recupera y el ACP da $0{,}410$; si $\psi_5=0{,}1$, $0{,}949$ contra $0{,}952$. El ruido propio de un indicador lo hace parecer más importante en la componente que en el modelo.

En las ciudades el contraste es la ciclovía. Con tres **componentes** su comunalidad es $0{,}881$, porque casi se convierte en la tercera componente (aporta el $65\,\%$ de ese eje), mientras que con tres **factores** es $0{,}084$. En total, $13{,}04$ contra $12{,}02$ de $15$.

*Diagrama: **Comunalidad con 3 componentes y con 3 factores.** Casi todos los indicadores quedan igual; las diferencias están donde hay unicidad alta: la ciclovía (de $0{,}084$ a $0{,}881$) y el viaje (de $0{,}574$ a $0{,}819$).* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/06-analisis-factorial.html#06-diagrama-9))

> **Laboratorio interactivo: Mueve la unicidad de un indicador y mira cómo el ACP y el análisis factorial le asignan cargas distintas**
>
> En un juguete de cinco indicadores y un factor, subes la unicidad del quinto y comparas su carga verdadera, la del análisis factorial y la de la primera componente. Con las 60 ciudades comparas las comunalidades de $k$ componentes y $k$ factores, con la ciclovía resaltada. ¿Para qué $k$ se parecen más?
>
> En el juguete hay un factor y cuatro indicadores con carga 0,9; el quinto tiene la unicidad que elijas (mucho ruido propio). Cada análisis estima la carga del quinto. Con las ciudades se compara la comunalidad: la parte de la varianza de cada indicador que explican las componentes o los factores. Mira ciclovía.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/06-analisis-factorial.html#06-lab-2

Las **puntuaciones factoriales** (*factor scores*) del modelo con tres factores de las ciudades son $(2{,}53;\ 0{,}23;\ 3{,}51)$ para La Capital, $(-1{,}31;\ 1{,}80;\ 0{,}63)$ para Dunas y $(-0{,}79;\ -1{,}32;\ 0{,}52)$ para Ventisca. No se observan, se estiman (por regresión: $\hat f=L^\top\Sigma^{-1}z$ con las cargas), y no son exactas; las componentes del ACP sí, porque son una combinación lineal de $z$. Aun así se parecen: el primer factor y la primera componente tienen correlación $0{,}98$, y el segundo y la segunda, $0{,}97$. La diferencia aparece en el tercero: La Capital tiene $3{,}51$ en un factor que explica solo el $4{,}3\,\%$ de la varianza, una señal de que sus puntuaciones son frágiles.

**¿Cuál usar?** El ACP, para resumir, comprimir o construir un índice: no supone nada y sirve siempre. El análisis factorial, si hay una teoría de causas latentes que probar (tests psicológicos, encuestas de satisfacción) o si el ruido de cada medida pesa. Dos advertencias: los factores no son únicos (sección 3) y sus nombres son interpretaciones.

### Práctica (en la terminal): Ajusta un modelo de dos factores con `sklearn.decomposition.FactorAnalysis(rotation="varimax")` en Python y con `factanal` en R, y compara cargas, unicidades y comunalidades con las del ACP.

Vas a repetir en Python y en R el análisis del capítulo. La carpeta `multivariante` la crea el [cap. 1](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html); si llegaste directo, créala así y baja los datos:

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

1. En Python. Guarda este programa como `factorial.py` en la carpeta.

```
"""Análisis factorial de las 60 ciudades: dos factores, rotación varimax, comunalidades y comparación con el ACP.
Uso: python factorial.py   (en la carpeta multivariante, con el entorno activado; escribe factorial.png)"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.decomposition import PCA, FactorAnalysis
from sklearn.preprocessing import StandardScaler

from ciudades import ciudades, indicadores

df = ciudades()
I = indicadores()
n, p = len(df), len(I)
Z = StandardScaler().fit_transform(df[I])        # centra y reduce con 1/n, la convención del curso

fa = FactorAnalysis(n_components=2, rotation="varimax").fit(Z)
L = fa.components_.T                              # cargas rotadas (15 x 2)
orden = np.argsort(-(L ** 2).sum(0))              # factores de mayor a menor varianza
L = L[:, orden]
com = (L ** 2).sum(1)                             # comunalidades
uni = fa.noise_variance_                          # unicidades

tabla = pd.DataFrame(np.c_[L, com, uni], index=I, columns=["F1", "F2", "comunalidad", "unicidad"])
print(tabla.round(3).to_string())
print("\nvarianza de cada factor (de 15):", np.round((L ** 2).sum(0), 2), " total:", round(com.sum(), 2))

# el ACP reparte también el ruido propio de cada indicador: con 2 y con 3 componentes la ciclovía no se parece a la del modelo
j = I.index("ciclovia")
for k in (2, 3):
    pca = PCA(n_components=k).fit(Z)
    lam = pca.explained_variance_ * (n - 1) / n          # valores propios de R (la convención 1/n)
    G = pca.components_.T * np.sqrt(lam)
    hacp = (G ** 2).sum(1)
    print("\nACP con %d componentes: comunalidad de la ciclovía %.3f, total %.2f   (AF con 2 factores: %.3f, total %.2f)"
          % (k, hacp[j], hacp.sum(), com[j], com.sum()))

# la rotación no cambia lo que el modelo reproduce: L Lt + Psi
fa0 = FactorAnalysis(n_components=2).fit(Z)
L0 = fa0.components_.T
S0 = L0 @ L0.T + np.diag(fa0.noise_variance_)
R = Z.T @ Z / n
print("\nresiduo máximo de R - (L Lt + Psi): %.3f" % np.abs(R - S0).max())

fig, ax = plt.subplots(figsize=(5, 6))
im = ax.imshow(L, cmap="coolwarm", vmin=-1, vmax=1)
ax.set_xticks(range(2), ["F1", "F2"])
ax.set_yticks(range(p), I)
for i in range(p):
    for k in range(2):
        ax.text(k, i, f"{L[i, k]:.2f}", ha="center", va="center", fontsize=8)
fig.colorbar(im, shrink=0.7)
ax.set_title("Cargas rotadas (varimax)")
fig.tight_layout()
fig.savefig("factorial.png", dpi=130)
print("figura en factorial.png")
```

```
python factorial.py
```

2. En R. Guarda este guion como `factorial.R` y córrelo (`factanal` viene con R, sin instalar nada), o pégalo en [webR](https://webr.r-wasm.org/latest/).

```
# Análisis factorial de las 60 ciudades con factanal (máxima verosimilitud, varimax): cargas, unicidades y prueba del número de factores
d <- read.csv("https://aaramirez.github.io/mate-multivariante/datos/ciudades.csv", fileEncoding = "UTF-8")
ind <- c("temperatura", "lluvia", "sol", "alquiler", "canasta", "pasaje", "esperanza", "medicos", "mortalidad",
         "viaje", "ciclovia", "publico", "desempleo", "ingreso", "informal")
x <- scale(d[, ind])
f2 <- factanal(x, factors = 2, rotation = "varimax")     # varimax con normalización de Kaiser (lo que hace R por defecto)
cat("factanal con la normalización de Kaiser (por defecto):\n")
print(f2$loadings, cutoff = 0.3)
f0 <- factanal(x, factors = 2, rotation = "none")        # las mismas cargas sin rotar; las giramos sin normalizar, como scikit-learn
v <- varimax(loadings(f0), normalize = FALSE)
cat("\nvarimax sin normalizar (el de la práctica en Python):\n")
print(v$loadings, cutoff = 0.3)
cat("\nUnicidades (las menores primero):\n")
print(round(sort(f2$uniquenesses), 3))
cat("\nPrueba de que 2 factores bastan: chi2 =", round(f2$STATISTIC, 2), " gl =", f2$dof, " p =", signif(f2$PVAL, 3), "\n")
for (k in 1:4) {
  fk <- factanal(x, factors = k)
  cat("factores:", k, " p =", signif(fk$PVAL, 3), "\n")
}
```

```
Rscript factorial.R
```

**Qué observar:** con dos factores las cargas rotadas siguen siendo fáciles de nombrar: el factor 1 reúne alquiler, canasta, médicos e ingreso ($0{,}91$ a $0{,}95$; la informalidad y el desempleo cargan $-0{,}90$ y $-0{,}89$) y el factor 2 reúne temperatura, sol y lluvia ($0{,}97$; $0{,}95$; $-0{,}95$); explican $8{,}09$ y $3{,}34$ de las $15$ unidades, el $76{,}2\,\%$. El tercer factor del texto desaparece y el viaje pasa a cargar en el primero ($0{,}59$, con comunalidad $0{,}36$). La ciclovía tiene unicidad $0{,}954$ y comunalidad $0{,}046$; el ACP le da $0{,}045$ con dos componentes y $0{,}881$ con tres, de modo que la diferencia con el modelo aparece cuando la componente adicional «se come» a la ciclovía. La comunalidad total es $11{,}43$ en el modelo y $11{,}75$ con dos componentes. El residuo máximo de $R-(LL^\top+\Psi)$ sube a $0{,}42$ (entre viaje y ciclovía), contra $0{,}336$ del texto con tres factores: es lo que cuesta un factor menos. En R, la prueba da $\chi^2=172{,}8$ con $76$ grados de libertad y $p\approx2\times10^{-9}$, igual que la tabla: con $n=60$ dos factores no bastan según la prueba. Con dos factores la normalización de Kaiser de `factanal` y el `varimax(..., normalize = FALSE)` dan casi lo mismo ($8{,}03$ y $3{,}41$ contra $8{,}09$ y $3{,}34$), a diferencia de tres factores. La unicidad de la ciclovía en R es $0{,}955$ y no $0{,}954$ porque `factanal` converge más estrictamente. El **signo** de un factor es arbitrario.

> **En la práctica.** **Dónde vive el análisis factorial.** `FactorAnalysis` de `scikit-learn`, y `factanal` y `psych::fa` en R, ajustan el modelo por máxima verosimilitud y otros métodos. Se usa en psicometría (la inteligencia, los cinco grandes rasgos de personalidad) y en encuestas de satisfacción, para construir escalas y comprobar que los ítems miden lo mismo.

## Ejercicios

**Ejercicio 6.1** ★☆☆. Un modelo de un factor tiene cargas $\ell_1=0{,}8$ y $\ell_2=0{,}6$ en dos indicadores estandarizados. Halla las comunalidades, las unicidades y la correlación entre los indicadores.

**Pista.** $h_j^2=\ell_j^2$, $\psi_j=1-h_j^2$ y la correlación es $\ell_1\ell_2$.

**Solución.** $h_1^2=0{,}64$, $h_2^2=0{,}36$, $\psi_1=0{,}36$, $\psi_2=0{,}64$ y $r_{12}=0{,}8\cdot0{,}6=0{,}48$.

**Ejercicio 6.2** ★☆☆. La ciclovía tiene cargas $(0{,}228;\ 0{,}010;\ -0{,}177)$ en los tres factores. Calcula su comunalidad y su unicidad y compáralas con la comunalidad $0{,}881$ del ACP con tres componentes.

**Solución.** $h^2=0{,}0520+0{,}0001+0{,}0313=0{,}084$ y $\psi=0{,}916$. El ACP le atribuye diez veces más: su tercera componente casi es la ciclovía sola.

**Ejercicio 6.3** ★★☆. Con $L=\begin{pmatrix}0{,}8&0{,}2\\0{,}2&0{,}8\end{pmatrix}$ y una rotación de $45^\circ$, $Q=\begin{pmatrix}c&-s\\s&c\end{pmatrix}$ con $c=s=1/\sqrt2$, calcula $L Q$ y comprueba que las comunalidades y la correlación entre los dos indicadores (el producto escalar de sus filas) no cambian.

**Pista.** Cada fila de $L Q$ es la fila de $L$ por $Q$.

**Solución.** $L Q=\begin{pmatrix}0{,}7071&-0{,}4243\\0{,}7071&0{,}4243\end{pmatrix}$. Las comunalidades son $0{,}5+0{,}18=0{,}68$ en las dos, como antes ($0{,}64+0{,}04$). La correlación es $0{,}5-0{,}18=0{,}32=0{,}8\cdot0{,}2+0{,}2\cdot0{,}8$. Cambió la lectura (un factor es ahora «suma» y el otro «diferencia») pero no el modelo.

**Ejercicio 6.4** ★★☆. Calcula los grados de libertad $\bigl((p-k)^2-(p+k)\bigr)/2$ para $p=15$ con $k=3$ y $k=5$, y el mayor $k$ con grados de libertad no negativos para $p=6$ indicadores. ¿Qué significa un valor negativo?

**Solución.** Con $k=3$: $(144-18)/2=63$; con $k=5$: $(100-20)/2=40$. Con $p=6$: $k=3$ da $(9-9)/2=0$ y $k=4$ da $(4-10)/2<0$, así que $k\le3$. Un valor negativo significa más parámetros libres que correlaciones distintas: el modelo se ajustaría sin error y no se podría probar nada.

**Ejercicio 6.5** ★★☆. En el modelo oblicuo la comunalidad del indicador $j$ es $h_j^2=\sum_{m,l}p_{jm}p_{jl}\varphi_{ml}$. Con dos factores de correlación $\varphi=0{,}5$ y un indicador de patrón $(0{,}6;\ 0{,}4)$, halla $h^2$ y compárala con lo que daría ignorar la correlación entre los factores.

**Solución.** $h^2=0{,}36+0{,}16+2\cdot0{,}6\cdot0{,}4\cdot0{,}5=0{,}76$. Sin la correlación saldría $0{,}52$: sumar los cuadrados de las cargas del patrón subestima la comunalidad.

**Ejercicio 6.6** ★★★. En el juguete con cuatro indicadores de carga $0{,}9$ y un quinto de carga $0{,}316$ ($\psi_5=0{,}9$), el mayor valor propio de $R$ es $\mu=3{,}557$. Con [(6.5)](https://aaramirez.github.io/mate-multivariante/06-analisis-factorial.html#eq:mv06-acpaf), halla la razón $u_5/u_1$ y compárala con $\ell_5/\ell_1$.

**Pista.** La unicidad de los cuatro primeros es $\psi_1=1-0{,}81=0{,}19$.

**Solución.** $u_5/u_1=\dfrac{0{,}316/(3{,}557-0{,}9)}{0{,}9/(3{,}557-0{,}19)}=\dfrac{0{,}119}{0{,}267}=0{,}446$, mientras que $\ell_5/\ell_1=0{,}351$: la componente le da un $27\,\%$ más de peso relativo al indicador ruidoso, y su correlación con ella es $0{,}410$ y no $0{,}316$.

Y un ejercicio más sobre la identificación.

**Ejercicio 6.7** ★★★. En un modelo de un factor con tres indicadores, demuestra que $\ell_1^2=r_{12}r_{13}/r_{23}$ y calcula $\ell_1$ y $\psi_1$ para $r_{12}=0{,}6$, $r_{13}=0{,}5$, $r_{23}=0{,}4$. ¿Qué pasa si $r_{23}$ es muy pequeña?

**Pista.** Con un factor, $r_{jl}=\ell_j\ell_l$ para $j\ne l$.

**Solución.** $\dfrac{r_{12}r_{13}}{r_{23}}=\dfrac{\ell_1\ell_2\cdot\ell_1\ell_3}{\ell_2\ell_3}=\ell_1^2$. Con los números, $\ell_1^2=0{,}6\cdot0{,}5/0{,}4=0{,}75$, $\ell_1=0{,}866$ y $\psi_1=0{,}25$. Si $r_{23}$ es muy pequeña, el cociente supera 1 y da una comunalidad mayor que 1: un caso de Heywood, porque los datos no son compatibles con el modelo.

## Con la IA

### Prompt para la IA: Revisa mi análisis factorial

```
Te paso mis cargas rotadas, las comunalidades, las unicidades, el método de estimación y la rotación. Dime, en orden: si algún indicador tiene comunalidad menor de 0,3 y qué haría con él; qué nombre le pondrías a cada factor y con qué indicadores lo justificas; si el número de factores es defendible con la prueba de razón de verosimilitud y con la lectura; si hay casos de Heywood; y si una rotación oblicua cambiaría la lectura. No supongas que la rotación es la única posible: dime qué conclusiones dependen de ella.
```

## La idea clave

El análisis factorial supone $z=L f+e$ y por eso $R\approx LL^\top+\Psi$: cada indicador se parte en comunalidad (lo que comparte con los factores) y unicidad (lo suyo). Como $L$ y $L Q$ reproducen lo mismo para cualquier $Q$ ortogonal, las cargas se fijan con una regla, y varimax busca la estructura simple. Se estima por factores principales o por máxima verosimilitud. Frente al ACP, que reparte toda la varianza, el análisis factorial deja aparte el ruido de cada indicador: por eso la ciclovía vale $0{,}084$ en uno y $0{,}881$ en el otro.

*El análisis factorial modela las correlaciones con causas latentes; la rotación no cambia el ajuste, solo la lectura.*

## Pruébate

### Pruébate

- **¿Qué es la comunalidad de un indicador?**
  Respuesta: La parte de su varianza que explican los factores comunes, $h_j^2=\sum_m\ell_{jm}^2$; la unicidad es $1-h_j^2$.
- **¿Por qué las cargas no son únicas?**
  Respuesta: Porque $L$ y $L Q$ con $Q$ ortogonal dan la misma $LL^\top+\Psi$: solo se determinan salvo una rotación.
- **¿Qué busca el criterio varimax?**
  Respuesta: El giro ortogonal que maximiza la varianza de los cuadrados de las cargas por factor, para que cada indicador cargue casi solo en uno.
- **¿Cuándo dan casi lo mismo el ACP y el análisis factorial?**
  Respuesta: Cuando las unicidades son parecidas; si difieren, el ACP infla a los indicadores ruidosos.
- **¿Qué es un caso de Heywood?**
  Respuesta: Una comunalidad mayor que 1 (unicidad negativa) en la estimación, señal de que el modelo pide demasiado.
- **¿Por qué el ACP y el análisis factorial dan comunalidades tan distintas para la ciclovía?**
  Respuesta: Porque el ACP la vuelve casi una componente ($0{,}881$) y el modelo factorial deja casi toda como error específico ($0{,}084$).

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué diferencia hay entre el análisis factorial exploratorio y el confirmatorio?
   Pista: busca «confirmatory factor analysis lavaan».
2. ¿Qué criterios hay para decidir el número de factores además de la prueba $\chi^2$?
   Pista: busca «Horn parallel analysis psych fa.parallel» y «Velicer minimum average partial».
3. ¿En qué se diferencian las puntuaciones factoriales de Bartlett y las de regresión (Thomson), y por qué cambian si se cambia la rotación?
   Pista: busca «factor scores regression Bartlett».

## Para saber más

### Para saber más

- [Factor analysis](https://en.wikipedia.org/wiki/Factor_analysis) · el modelo, las rotaciones y la historia, en inglés
- [Varimax rotation](https://en.wikipedia.org/wiki/Varimax_rotation) · el criterio y el algoritmo, en inglés
- [sklearn.decomposition.FactorAnalysis](https://scikit-learn.org/stable/modules/generated/sklearn.decomposition.FactorAnalysis.html) · la clase de la práctica
- [factanal](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/factanal.html) · la función de R, con la prueba de razón de verosimilitud
- [psych](https://cran.r-project.org/package=psych) · el paquete de R con fa, rotaciones oblicuas y análisis paralelo
- [Spearman (1904), General intelligence, objectively determined and measured](https://doi.org/10.2307/1412107) · el artículo que inició el análisis factorial, en inglés
- [Exploratory factor analysis](https://en.wikipedia.org/wiki/Exploratory_factor_analysis) · el análisis factorial exploratorio y sus decisiones, en inglés
