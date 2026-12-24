---
titulo: "Introducción al análisis de datos: tablas, escalas y distancias"
curso: "Análisis multivariante"
posicion: "Capítulo 01 de 11"
url: https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Introducción al análisis de datos: tablas, escalas y distancias

*Pregunta a una tabla de 60 ciudades cuál se parece más a La Capital y recibirás tres respuestas según la distancia: Vista Hermosa con la euclídea de la tabla tal como viene (manda el alquiler y el ingreso en pesos, que dan el 82,9 % del cuadrado de la distancia), y Sauces con la estandarizada y con la de Mahalanobis. Cambia los grados Celsius por Fahrenheit y, con cuatro indicadores, 21 de las 60 ciudades pasan a tener otra vecina más cercana, sin que ninguna ciudad haya cambiado. Antes de cualquier método hay que decidir qué es estar cerca. Este capítulo presenta el país ficticio y las tablas con las que trabaja todo el curso, repasa la historia de los métodos, los clasifica por su objetivo, ordena las escalas de medida y demuestra que la distancia de Mahalanobis es una distancia, que la χ² entre perfiles es una euclídea ponderada y que centrar es proyectar.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html.

El material de Matemática está en proceso de curado: puede tener errores.

Una empresa que decide dónde abrir sucursales o un ministerio que reparte presupuesto tienen el mismo problema: una tabla con muchas filas y columnas que ningún ojo abarca. El **análisis multivariante** (*multivariate analysis*) es el conjunto de métodos que resumen, agrupan y explican tablas así. Casi todos tratan cada fila como un punto de un espacio, de modo que «parecerse» sea «estar cerca»; y como estar cerca depende de la distancia, ese es el primer asunto del curso. De los cursos previos se usan [Álgebra lineal avanzada](https://aaramirez.github.io/mate-algebra-lineal-avanzada/) (producto interno, valores propios, formas cuadráticas) y [Modelos lineales](https://aaramirez.github.io/mate-modelos-lineales/) (la proyección); la χ² de Pearson de las tablas de contingencia está en [Inferencia estadística](https://aaramirez.github.io/mate-inferencia/09-tablas-de-contingencia-y-ajuste.html).

**Observación 1.1** (El país y sus datos: todo es ficticio). Todo lo que sigue es inventado: el país, sus ciudades y las cifras. Es un país de 600 km de ancho (eje $x$) por 1 200 km de alto (eje $y$, de sur a norte) con **60 ciudades** en tres regiones de 20: el **Norte** ($y$ de 820 a 1 170 km: cálido, seco y soleado), el **Centro** (de 420 a 770: el más rico, con **La Capital**, de 2 850 mil habitantes) y el **Sur** (de 30 a 380: fresco y lluvioso). La moneda es el peso. Otras ciudades con nombre propio: Puerto Alba (capital del Norte, 1 120 mil), Tres Ríos (Centro, 940 mil), Puerto Frío (capital del Sur, 610 mil), Dunas (la más cálida y seca) y Ventisca (fría), y Valle Sereno, una ciudad «promedio» que reaparecerá. Nueve ciudades tienen metro y diez, puerto.

De cada ciudad se tienen **15 indicadores** de cinco grupos: *clima* (temperatura en °C, lluvia en mm al año, horas de sol al año), *costo* (alquiler y canasta básica en pesos al mes, pasaje de bus en pesos), *salud* (esperanza de vida en años, médicos por 1 000 habitantes, mortalidad infantil por 1 000 nacidos vivos), *transporte* (minutos de viaje al trabajo, km de ciclovía por 100 000 habitantes, porcentaje de viajes en transporte público) y *empleo* (desempleo en %, ingreso medio en pesos al mes, empleo informal en %). Además hay una tabla de contingencia de 60 ciudades por el **medio de transporte** que usa la gente para ir al trabajo (a pie, bicicleta, bus, metro, auto y moto; $n=20\,142$ personas), una encuesta de 500 residentes con cinco preguntas categóricas y una tabla de distancias por carretera entre 12 ciudades.

*Diagrama: **La misma tabla, dos nubes.** A la izquierda, las 60 ciudades como puntos en el plano del ingreso y la esperanza de vida (estandarizados), coloreadas por región: la **nube de individuos**. A la derecha, los indicadores como flechas cuyo ángulo con la del ingreso es el arcocoseno de su correlación con él: la **nube de variables**. Alquiler y esperanza de vida (0,86 y 0,81) quedan cerca del ingreso; el empleo informal y el desempleo (−0,86 y −0,83), al lado opuesto; la temperatura (−0,01), perpendicular.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html#01-diagrama-6))

## Reseña histórica: de Pearson y Hotelling a Benzécri

> **Imagínalo así.** Los mapas del siglo XIX dibujaban cada país con la mejor proyección posible de una esfera sobre un papel plano: ninguna es perfecta, y cada una deforma algo distinto. Los métodos multivariantes hacen lo mismo con una tabla: buscan la vista plana que menos deforma, y la historia del tema es la historia de qué se entiende por «menos deformar».

La historia empieza con un problema de ajuste. En 1901 **Karl Pearson** (*On lines and planes of closest fit to systems of points in space*) pregunta cuál es la recta, o el plano, que mejor se acerca a una nube de puntos, y la mide por la suma de los cuadrados de las distancias perpendiculares. Es la geometría que este curso retoma en el [cap. 2](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html). En 1904 **Charles Spearman**, estudiando las notas de escolares en varias materias, propone que todas dependen de un factor general de inteligencia: es el origen del análisis factorial (*factor analysis*; [cap. 6](https://aaramirez.github.io/mate-multivariante/06-analisis-factorial.html)). En 1933 **Harold Hotelling** vuelve sobre el problema de Pearson desde la estadística: busca combinaciones lineales de las variables, no correlacionadas entre sí, de varianza máxima, y las llama **componentes principales** (*principal components*; [cap. 4](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html)).

El año 1936 concentra varias ideas. **Ronald Fisher** propone la combinación lineal que mejor separa grupos conocidos (el análisis discriminante, *discriminant analysis*), con el ejemplo de las tres especies de lirios; **Prasanta Mahalanobis** publica la distancia generalizada que lleva su nombre; **Hotelling** propone la correlación canónica (*canonical correlation*) entre dos conjuntos de variables; y **Carl Eckart y Gale Young** demuestran cuál es la mejor aproximación de una matriz por otra de rango menor, resultado central del [cap. 2](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html). Los métodos de agrupación y escalamiento llegan después: **Warren Torgerson** (1952) con el escalamiento multidimensional (*multidimensional scaling*) y **Joe Ward** (1963) con la jerarquía que minimiza el aumento de varianza dentro de los grupos.

Tablas de frecuencias y de preguntas con respuesta categórica pedían otra cosa. Con antecedentes en trabajos de Hirschfeld, Fisher y Guttman de los años treinta y cuarenta, **Jean-Paul Benzécri** y su escuela, en París, desarrollaron en los años sesenta el **análisis de correspondencias** (*correspondence analysis*) y una forma de trabajar, la *analyse des données* («análisis de datos», con su libro de 1973), en la que la geometría de las nubes de puntos viene primero y la probabilidad después. Esa tradición, de Lebart, Morineau y otros, es la de este curso: nubes, distancias y proyecciones, y los cálculos con una sola herramienta, la descomposición en valores singulares (*singular value decomposition*). Casi todo estaba en el papel desde 1936, pero calcular valores propios a mano tomaba días; con los computadores de los años sesenta pasó a ser rutina.

*Diagrama: **Ocho hitos entre 1901 y 1973.** Pearson (1901) y Hotelling (1933) para las componentes principales; Spearman (1904) para el análisis factorial; 1936 con Fisher, Mahalanobis, Hotelling (correlación canónica) y Eckart-Young; Torgerson (1952) y Ward (1963); y Benzécri (años sesenta, libro de 1973) con las correspondencias.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html#01-diagrama-1))

## Clasificación de los métodos multivariantes: describir, reducir, agrupar, explicar

Los métodos se ordenan por lo que se busca. **Describir** es calcular lo que cualquier tabla permite: medias, varianzas, correlaciones, distancias entre filas. **Reducir** es encontrar pocos ejes que resuman muchas variables, sin perder demasiado: componentes principales y análisis factorial para variables numéricas, correspondencias para tablas de frecuencias y para respuestas categóricas, escalamiento cuando solo hay distancias. **Agrupar** es formar clases de individuos parecidos (conglomerados, *clustering*). **Explicar** es usar las variables para separar grupos conocidos (el discriminante, [cap. 10](https://aaramirez.github.io/mate-multivariante/10-discriminante.html)) o para relacionar dos conjuntos de variables (la correlación canónica, [cap. 11](https://aaramirez.github.io/mate-multivariante/11-correlacion-canonica-y-escalamiento.html)).

*Diagrama: **Objetivo y tipo de datos.** Las filas distinguen variables cuantitativas, tablas de frecuencias, variables cualitativas y solo distancias; las columnas, describir, reducir, agrupar y explicar. Cada celda nombra el método y el capítulo donde se estudia. Agrupar y explicar suelen trabajar sobre los ejes que dejó el paso de reducir.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html#01-diagrama-3))

Los cuatro verbos son pasos de un mismo camino. Siempre hay una **tabla**; hay que decidir una **métrica** (qué es estar cerca) y unos **pesos** (cuánto cuenta cada fila); un **ajuste** busca el subespacio donde la nube se ve mejor; y unas **ayudas a la interpretación** (contribuciones, calidad de representación, número de ejes) dicen cuánto confiar en lo que se ve. Este capítulo trata los dos primeros pasos y el [cap. 2](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html) el tercero.

*Diagrama: **El camino de un análisis multivariante.** Tabla de 60 ciudades por 15 indicadores; métrica y pesos; ajuste por valores singulares; ayudas a la interpretación. Una flecha punteada vuelve al segundo paso: si el plano no convence, se cambia la métrica, los pesos o los datos.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html#01-diagrama-2))

## Medición y escalas: nominal, ordinal, de intervalo y de razón

> **Imagínalo así.** Las medallas de una carrera dicen quién llegó primero, segundo y tercero, pero no si el primero ganó por un segundo o por una hora. El cronómetro sí lo dice, y además permite decir que alguien tardó el doble que otro. Son dos maneras de medir la misma carrera, y no admiten las mismas cuentas.

**Medir** (*to measure*) es asignar números a las propiedades de los individuos conservando alguna estructura. El psicólogo **S. S. Stevens** (1946) distinguió cuatro **escalas** (*scales of measurement*) según lo que el número conserva, y de eso depende qué operaciones tienen sentido:

- **Nominal** (*nominal*): el número es un nombre. Región, medio de transporte, tener o no metro. Solo se puede decir si dos individuos coinciden y contar cuántos hay de cada clase.
- **Ordinal** (*ordinal*): hay orden, pero los intervalos no son comparables. Satisfacción baja, media o alta; el puesto de una ciudad por población. Se pueden ordenar y usar la mediana, pero la media de «baja» y «alta» no existe.
- **De intervalo** (*interval*): las diferencias son comparables, pero el cero es una convención. La temperatura en °C: de 10 a 20 °C hay el mismo salto que de 20 a 30 °C, pero 40 °C **no** es «el doble» de 20 °C, como se ve al pasar a Fahrenheit, donde son 104 y 68.
- **De razón** (*ratio*): hay un cero real y por eso también se comparan cocientes. Ingreso en pesos, lluvia en milímetros, minutos de viaje.

Cada escala permite las operaciones de las anteriores y agrega una: igualdad, orden, diferencias (y por tanto el promedio) y cociente. Las escalas se reconocen por la **transformación que no cambia el significado**: renombrar categorías en la nominal, cualquier función creciente en la ordinal, $y=ax+b$ con $a>0$ en la de intervalo (por eso °C y °F dicen lo mismo) y $y=ax$ con $a>0$ en la de razón (por eso pesos y miles de pesos también).

*Diagrama: **La escalera de las escalas.** Nominal (región), ordinal (satisfacción), de intervalo (temperatura en °C) y de razón (ingreso en pesos), con las preguntas que cada una permite contestar y las operaciones que agrega.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html#01-diagrama-4))

> **Laboratorio interactivo: Clasifica las escalas: arrastra cada variable a nominal, ordinal, de intervalo o de razón y mira qué operaciones permite cada una**
>
> Trece variables de los datos del curso: unas son indicadores de las ciudades y otras vienen de la encuesta o del mapa. Colócalas en la escala que crees (tocando o arrastrando) y pulsa «Comprobar»: cada una se marca como acertada o no y lleva una prueba hecha con los datos reales, por ejemplo el cociente de dos temperaturas en °C y en °F, o la mediana de una variable ordinal. ¿Cuáles te costaron más? ¿Por qué casi todos los indicadores numéricos del curso son de razón?
>
> Toca una variable para elegirla y toca el recuadro de una escala para colocarla, o arrástrala hasta él. Cuando las tengas todas (o las que quieras), pulsa «Comprobar».
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html#01-lab-4

Los métodos sobre la tabla $X$ suponen **variables cuantitativas** (de intervalo o de razón) y los de contingencias, **frecuencias**. Una variable ordinal o nominal no se mete en una distancia euclídea codificándola 1, 2, 3: se recodifica por categorías, que es el análisis de correspondencias múltiples ([cap. 8](https://aaramirez.github.io/mate-multivariante/08-correspondencias-multiples.html)).

## Tablas de datos: individuos × variables, contingencias y disimilitudes

**Definición 1.2** (los tres tipos de tabla). Una **tabla de individuos por variables** (*data matrix*) es una matriz $X$ de $n$ filas (individuos) y $p$ columnas (variables), con $x_{ij}$ el valor de la variable $j$ en el individuo $i$. Una **tabla de contingencia** (*contingency table*) es una matriz $N$ de conteos $n_{ij}\ge0$: el número de individuos que tienen a la vez la modalidad $i$ de una variable cualitativa y la modalidad $j$ de otra. Una **tabla de disimilitudes** (*dissimilarity matrix*) es una matriz cuadrada simétrica $\Delta$ con $\delta_{ii}=0$ y $\delta_{ij}\ge0$, que dice qué tan distintos son dos individuos sin decir con qué variables.

En el curso, $X$ es la de 60 ciudades por 15 indicadores ($60\times15$); $N$ es la de 60 ciudades por 6 medios de transporte, con 20 142 personas; y la disimilitud es la matriz de distancias por carretera entre 12 ciudades. En las dos primeras se usan las dos formas de mirar la misma tabla: sus **filas** son $n$ puntos en $\mathbb R^p$ (la **nube de individuos**, *cloud of individuals*) y sus **columnas**, $p$ vectores en $\mathbb R^n$ (la **nube de variables**). La figura del comienzo las muestra juntas; el [cap. 2](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html) demuestra que ajustarlas es una sola operación.

*Diagrama: **Tres tablas del curso con cifras reales.** Cuatro ciudades con tres indicadores; tres ciudades por los seis medios de transporte; y cinco de las doce ciudades de la tabla de carreteras. En la tercera no hay variables: solo hay distancias.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html#01-diagrama-5))

Una tabla de individuos por variables se escribe con la notación que sigue todo el curso: $x_i\in\mathbb R^p$ es la fila $i$, $x^j\in\mathbb R^n$ la columna $j$, $g=\frac1n\sum_ix_i$ el centro de gravedad (*center of gravity*). De una disimilitud se puede ir a una nube con el escalamiento ([cap. 11](https://aaramirez.github.io/mate-multivariante/11-correlacion-canonica-y-escalamiento.html)). De una contingencia se pasa a **perfiles**: cada fila dividida entre su total, lo que lleva a la distancia χ² de la sección siguiente.

## Distancias: euclídea, ponderada, de Mahalanobis y χ²

**Definición 1.3** (distancia). Una **distancia** (*distance*, o métrica) sobre un conjunto $E$ es una función $d:E\times E\to[0,\infty)$ tal que, para todos $x,y,z\in E$: (1) $d(x,y)=0$ si y solo si $x=y$; (2) $d(x,y)=d(y,x)$; (3) $d(x,z)\le d(x,y)+d(y,z)$ (**desigualdad triangular**).

La más conocida es la **euclídea** (*Euclidean distance*), $d(x,y)=\sqrt{\sum_j(x_j-y_j)^2}$. Tiene un defecto que se ve en los datos: suma diferencias de indicadores medidos en unidades distintas. Entre La Capital y Vista Hermosa las diferencias son 610 pesos de alquiler, $-510$ pesos de ingreso, $-335$ horas de sol, 114 mm de lluvia, 70 pesos de canasta, $-3{,}9$ °C de temperatura, $-2{,}4$ años de esperanza de vida… Al cuadrado y sumadas, el alquiler pone el 48,8 % del cuadrado de la distancia, el ingreso el 34,1 % y el sol el 14,7 %: **tres indicadores dan el 97,6 %** y la esperanza de vida, la mortalidad o el desempleo no aparecen. La vecina más cercana de La Capital según esa distancia es Vista Hermosa, y refleja el alquiler y el ingreso, no la «calidad de vida» de las dos.

El remedio más simple es **ponderar**. Con una matriz $M$ simétrica y definida positiva, la distancia ponderada es

$$
d_M(x,y)=\sqrt{(x-y)^\top M\,(x-y)} .\tag{1.1}
$$

Con $M=I$ es la euclídea. Con $M=\operatorname{diag}(1/s_1^2,\dots,1/s_p^2)$, donde $s_j^2$ es la varianza de la variable $j$, es la **distancia estandarizada** (*standardized distance*): cada diferencia se mide en desviaciones típicas, de modo que cada indicador pesa lo mismo sin importar su unidad. Con $M=S^{-1}$, la inversa de la matriz de covarianzas, es la de Mahalanobis. Todas son distancias por este resultado.

**Proposición 1.4** (la distancia ponderada es una distancia). Si $M$ es simétrica y definida positiva, $d_M$ cumple las tres condiciones de la distancia.

**Demostración · [Proposición 1.4](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html#mv01-prop-dM).** Por el teorema espectral, $M=Q\Lambda Q^\top$ con $Q$ ortogonal y $\Lambda=\operatorname{diag}(\mu_1,\dots,\mu_p)$, $\mu_k>0$. Sea $A=Q\Lambda^{1/2}Q^\top$, simétrica e invertible, con $A^\top A=A^2=M$. Entonces $d_M(x,y)^2=(x-y)^\top A^\top A(x-y)=\|A(x-y)\|^2$: la distancia ponderada es la euclídea de las imágenes por $A$, $d_M(x,y)=\|Ax-Ay\|$. Las tres condiciones se heredan de la norma euclídea. (1) $\|A(x-y)\|=0$ si y solo si $A(x-y)=0$, y como $A$ es invertible, si y solo si $x=y$. (2) $\|A(y-x)\|=\|-A(x-y)\|=\|A(x-y)\|$. (3) Por la desigualdad triangular de la norma, $\|A(x-z)\|=\|A(x-y)+A(y-z)\|\le\|A(x-y)\|+\|A(y-z)\|$. $\blacksquare$

∎

Si $M$ solo fuera semidefinida, la condición (1) fallaría: con $M=\operatorname{diag}(1,0)$, dos puntos con la misma primera coordenada están «a distancia cero» sin ser el mismo. Por eso se pide definida positiva.

### La distancia de Mahalanobis

La estandarizada corrige las escalas, pero no las correlaciones. Alquiler, canasta, ingreso, esperanza de vida y empleo informal se mueven juntos en este país (el ingreso tiene correlación 0,858 con el alquiler, 0,809 con la esperanza de vida y $-0{,}855$ con el empleo informal), y una distancia que los cuenta uno por uno cuenta cinco veces la misma historia. **Prasanta Mahalanobis** (1936) propuso medir con la propia forma de la nube.

**Definición 1.5** (distancia de Mahalanobis). Sea $\Sigma$ la matriz de covarianzas (definida positiva) de las variables. La **distancia de Mahalanobis** (*Mahalanobis distance*) entre $x$ y $y$ es

$$
d_{\Sigma}(x,y)=\sqrt{(x-y)^\top\Sigma^{-1}(x-y)} .\tag{1.2}
$$

Con datos se usa la matriz $S$ de covarianzas de la tabla; en este curso se calcula con $n$ en el denominador, y con $n-1$ todas las distancias quedan multiplicadas por la misma constante, de modo que el orden de las vecinas no cambia.

**Teorema 1.6** (Mahalanobis es una distancia, y es la euclídea de la nube blanqueada). Si $\Sigma$ es simétrica y definida positiva, $d_\Sigma$ es una distancia, y es la distancia euclídea entre las variables transformadas $w=\Sigma^{-1/2}(x-\mu)$, que tienen covarianza la identidad.

**Demostración · [Teorema 1.6](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html#mv01-teo-mahal).** $\Sigma^{-1}$ es simétrica y definida positiva (sus valores propios son los inversos de los de $\Sigma$), así que $d_\Sigma=d_M$ con $M=\Sigma^{-1}$ y la proposición anterior da que es una distancia, con $A=\Sigma^{-1/2}=Q\Lambda^{-1/2}Q^\top$ si $\Sigma=Q\Lambda Q^\top$. Para la segunda parte: si $x$ tiene covarianza $\Sigma$, $w=\Sigma^{-1/2}(x-\mu)$ tiene covarianza $\Sigma^{-1/2}\Sigma\Sigma^{-1/2}=I$ (el cap. [3](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html) demuestra cómo se transforma una covarianza), y $\|w_x-w_y\|^2=(x-y)^\top\Sigma^{-1/2}\Sigma^{-1/2}(x-y)=d_\Sigma(x,y)^2$. $\blacksquare$

∎

Dicho en palabras, Mahalanobis **blanquea** (*whitens*) la nube, la vuelve esférica, y mide con la regla euclídea. Los puntos a distancia $c$ del centro forman un elipsoide con la forma de la nube. Con dos indicadores estandarizados y correlación $\rho$, la distancia al cuadrado al centro es $(z_1^2-2\rho z_1z_2+z_2^2)/(1-\rho^2)$ y el contorno $d=c$ es una elipse de semiejes $c\sqrt{1+\rho}$ y $c\sqrt{1-\rho}$, estirada sobre la diagonal si $\rho>0$. Con ingreso y esperanza de vida ($\rho=0{,}809$) y $c=2$, el círculo euclídeo de radio 2 contiene a 53 ciudades y la elipse a 54: no las mismas.

*Diagrama: **Círculo y elipse a distancia 2.** Ingreso y esperanza de vida estandarizados de las 60 ciudades. El círculo (discontinuo) es la distancia euclídea y la elipse (continua), la de Mahalanobis con correlación 0,809. Semiejes de la elipse: 2,69 sobre la diagonal y 0,87 a lo ancho.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html#01-diagrama-7))

> **Laboratorio interactivo: Las elipses de Mahalanobis: mueve la correlación de dos indicadores y mira qué ciudades quedan a la misma distancia del centro**
>
> Eliges dos indicadores y mueves la correlación entre $-0{,}95$ y $0{,}95$ (con la nube reconstruida para que cada eje conserve su media y su varianza), y el radio $c$. El círculo y la elipse se redibujan; las ciudades se colorean según estén dentro de la una, de la otra, de las dos o de ninguna, y la lectura cuenta cuántas hay en cada caso y compara con lo que daría una nube normal. ¿Qué pasa con $\rho=0$? ¿Cuántas ciudades están en la elipse y no en el círculo cuando la correlación es muy alta?
>
> Cada punto es una ciudad con los dos indicadores centrados y reducidos. El deslizador de ρ mezcla el segundo indicador con lo que le sobra al primero, de modo que la nube conserva la media y la varianza de cada eje y solo cambia la correlación (con «real» queda tal como está en los datos). Toca una ciudad para ver sus dos distancias.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html#01-lab-2

Con los 15 indicadores, la distancia de Mahalanobis de La Capital a su vecina más cercana, Sauces, es 4,949. Para Puerto Alba las vecinas son Tres Ríos con las dos primeras distancias y Sauces con la de Mahalanobis. La práctica de esta sección lo calcula con `scipy`.

### La distancia χ² entre perfiles

Cuando los datos son una tabla de contingencia $N=(n_{ij})$, con total $n$, se trabaja con las **frecuencias** $f_{ij}=n_{ij}/n$, los **márgenes** $f_{i\cdot}=\sum_jf_{ij}$ y $f_{\cdot j}=\sum_if_{ij}$ (las **masas** de filas y de columnas) y el **perfil fila** (*row profile*) $p_i=(f_{ij}/f_{i\cdot})_j$: la fracción de cada ciudad que usa cada medio. Dos ciudades se parecen si sus perfiles se parecen. Pero comparar perfiles con la euclídea ignora que unos medios son raros y otros comunes: una diferencia de 5 puntos porcentuales en el metro, que usa el 4,9 % del país, significa más que la misma diferencia en el bus, que usa el 34,4 %. La **distancia χ²** (*chi-squared distance*) lo corrige dividiendo cada columna entre su masa:

$$
d^2_{\chi^2}(i,i')=\sum_{j=1}^J\frac{1}{f_{\cdot j}}\left(\frac{f_{ij}}{f_{i\cdot}}-\frac{f_{i'j}}{f_{i'\cdot}}\right)^2 .\tag{1.3}
$$

**Proposición 1.7** (la distancia χ² es una euclídea ponderada). La distancia χ² entre las filas $i$ e $i'$ es la distancia euclídea ponderada $d_M$ entre sus perfiles con $M=\operatorname{diag}(1/f_{\cdot 1},\dots,1/f_{\cdot J})$. En particular es una distancia entre perfiles, y es la euclídea ordinaria entre los puntos $y_i=\big(f_{ij}/(f_{i\cdot}\sqrt{f_{\cdot j}})\big)_j$.

**Demostración · [Proposición 1.7](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html#mv01-prop-chi2).** Si $p_i$ es el perfil fila, [(1.3)](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html#eq:mv01-chi2) dice $d^2_{\chi^2}(i,i')=(p_i-p_{i'})^\top M(p_i-p_{i'})$ con $M$ diagonal, definida positiva porque todas las masas $f_{\cdot j}$ son positivas (una columna con total cero se quita de la tabla). Por [Proposición 1.4](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html#mv01-prop-dM), es una distancia entre perfiles. Con $y_{ij}=p_{ij}/\sqrt{f_{\cdot j}}$ resulta $\sum_j(y_{ij}-y_{i'j})^2=\sum_j(p_{ij}-p_{i'j})^2/f_{\cdot j}$, que es [(1.3)](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html#eq:mv01-chi2). $\blacksquare$

∎

El nombre viene de que, al promediar las distancias de las filas al **perfil medio** $(f_{\cdot j})_j$ con sus masas, se obtiene $\chi^2/n$, donde $\chi^2$ es el estadístico de Pearson de independencia; eso se demuestra en el [cap. 7](https://aaramirez.github.io/mate-multivariante/07-correspondencias-binarias.html), junto con la propiedad que justifica dividir entre las masas (la equivalencia distribucional).

**Con las ciudades.** Estos son los perfiles de La Capital y de Cardonal y el perfil medio de las 60 ciudades (las masas $f_{\cdot j}$):

|  | a pie | bicicleta | bus | metro | auto | moto |
|---|---|---|---|---|---|---|
| La Capital | 0,042 | 0,058 | 0,196 | 0,383 | 0,308 | 0,012 |
| Cardonal | 0,346 | 0,020 | 0,325 | 0 | 0,176 | 0,132 |
| perfil medio | 0,212 | 0,067 | 0,344 | 0,049 | 0,250 | 0,078 |

La euclídea entre los dos perfiles vale 0,538. La χ² da $d^2=3{,}754$, $d=1{,}9376$, y de ese cuadrado **el metro pone el 79,7 %**: en La Capital el 38,3 % va en metro y en Cardonal nadie, y como el metro solo lo usa el 4,9 % del país, esa diferencia pesa unas 20 veces su valor. Las vecinas χ² de La Capital son Sauces (0,272), Puerto Alba (0,347) y Tres Ríos (0,446), las tres con un perfil de transporte parecido al suyo.

*Diagrama: **Perfiles y distancia χ².** Izquierda: el porcentaje de cada ciudad que usa cada medio, y el perfil medio de las 60. Derecha: el aporte de cada medio al cuadrado de la distancia entre La Capital y Cardonal (3,7544): el metro pone 79,7 %, a pie 11,6 %, moto 4,9 %.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html#01-diagrama-8))

> **Laboratorio interactivo: La distancia χ² paso a paso: escribe dos filas de la tabla de transporte y mira los perfiles, los pesos de cada columna y la distancia que resulta**
>
> Eliges dos ciudades (o escribes los conteos que quieras). La tabla muestra los perfiles, el peso de cada medio en el país, lo que aporta cada columna a $d^2$ y el total, y las barras comparan los perfiles de las dos filas con el perfil medio. Antes de revelar, apuesta cuál medio aportará más. El botón «Dos filas casi iguales» carga La Capital y Sauces, y «Dos filas proporcionales» pone en B el doble de cada conteo de A. ¿Qué distancia da la pareja proporcional, y por qué? ¿Y si luego cambias solo el conteo del metro?
>
> Cada fila de la encuesta de movilidad se divide entre su total para tener un **perfil**: la fracción de gente de esa ciudad que usa cada medio. La distancia χ² resta los perfiles, eleva al cuadrado y divide cada columna entre su peso (la fracción de todo el país que usa ese medio): los medios raros pesan más. Cambia los números de las filas (la tabla se vuelve «personalizada») y mira cómo se mueven los perfiles y la distancia. Un número no puede ser negativo.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html#01-lab-3

### Práctica (en la terminal): Crea la carpeta de prácticas del curso, descarga los datos y calcula con `scipy.spatial.distance.cdist` las distancias euclídea, estandarizada y de Mahalanobis entre las ciudades

Vas a crear la carpeta `multivariante` con su entorno virtual, que usan todas las prácticas del curso; a descargar en ella `ciudades.py`, el módulo que contiene las 60 ciudades ficticias; y a comparar cuál es la ciudad más parecida a cada una según tres distancias. Los datos son ficticios. Necesitas Python 3.10 o más reciente. En Windows, `curl.exe` viene con Windows 10 y 11.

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

1. Guarda este programa como `distancias.py` en la carpeta `multivariante`. El módulo `ciudades.py` da la tabla con `ciudades()` y los nombres de los 15 indicadores con `indicadores()`.

```
"""Tres distancias entre las 60 ciudades: euclídea bruta, estandarizada y de Mahalanobis.
Uso: python distancias.py   (en la carpeta multivariante, con el entorno activado; escribe distancias.png)"""
import matplotlib.pyplot as plt
import numpy as np
from scipy.spatial.distance import cdist

from ciudades import ciudades, indicadores

df = ciudades()
X = df[indicadores()].to_numpy(float)
nombres = df["ciudad"].tolist()

# Varianzas y covarianza con n en el denominador (bias=True), como en el curso
var = X.var(axis=0)
VI = np.linalg.inv(np.cov(X.T, bias=True))

D = {
    "euclidea bruta": cdist(X, X, "euclidean"),
    "estandarizada": cdist(X, X, "seuclidean", V=var),
    "Mahalanobis": cdist(X, X, "mahalanobis", VI=VI),
}

def vecina(d, i):
    fila = d[i].copy()
    fila[i] = np.inf
    j = int(np.argmin(fila))
    return nombres[j], fila[j]

print(f"{'ciudad':<14}" + "".join(f"{k:<34}" for k in D))
for c in ["La Capital", "Puerto Alba", "Puerto Frío", "Valle Sereno"]:
    i = nombres.index(c)
    celdas = []
    for d in D.values():
        v, dist = vecina(d, i)
        celdas.append(f"{v} ({dist:.3f})")
    print(f"{c:<14}" + "".join(f"{s:<34}" for s in celdas))

# ¿en cuántas ciudades coinciden las vecinas más cercanas de las tres distancias?
vec = {k: [vecina(d, i)[0] for i in range(len(nombres))] for k, d in D.items()}
ks = list(D)
for a in range(3):
    for b in range(a + 1, 3):
        igual = sum(x == y for x, y in zip(vec[ks[a]], vec[ks[b]]))
        print(f"{ks[a]} y {ks[b]}: misma vecina en {igual} de {len(nombres)} ciudades")

# Dibujo: distancia de La Capital a las demás, con las tres métricas
i = nombres.index("La Capital")
fig, ejes = plt.subplots(1, 3, figsize=(11, 3.4))
for ax, (k, d) in zip(ejes, D.items()):
    orden = np.argsort(d[i])[1:9]
    ax.barh([nombres[j] for j in orden][::-1], d[i][orden][::-1], color="#4466cc")
    ax.set_title(k)
    ax.set_xlabel("distancia a La Capital")
plt.tight_layout()
plt.savefig("distancias.png", dpi=120)
plt.show()
```

2. Ejecútalo:

```
python distancias.py
```

**Qué observar:** la ciudad más parecida a cada una cambia con la métrica. Para La Capital sale Vista Hermosa con la euclídea bruta (873,515: manda el alquiler y el ingreso, medidos en pesos), y Sauces con la estandarizada (3,636) y con la de Mahalanobis (4,949). Las dos primeras distancias coinciden en la vecina de solo 10 de las 60 ciudades, la bruta y la de Mahalanobis en 3 y la estandarizada y la de Mahalanobis en 13. Si `plt.show()` abre una ventana, ciérrala: `distancias.png` ya quedó guardado.

## Centrar y reducir: la métrica cambia la geometría

La mayoría de los métodos empieza por **centrar** la tabla, restar a cada columna su media, de modo que el centro de gravedad quede en el origen y los ejes pasen por él. Hay una forma matricial de hacerlo, y de verla como proyección.

**Proposición 1.8** (centrar es proyectar). Sea $\mathbf 1\in\mathbb R^n$ el vector de unos y $J=I-\frac1n\mathbf 1\mathbf 1^\top$. Entonces: (a) $Jx=x-\bar x\,\mathbf 1$, donde $\bar x=\frac1n\mathbf 1^\top x$; (b) $J^\top=J$ y $J^2=J$, es decir, $J$ es la **proyección ortogonal** sobre $\mathbf 1^\perp=\{v:\mathbf 1^\top v=0\}$; (c) $J\mathbf 1=0$ y $\operatorname{tr}J=n-1$; (d) la matriz de covarianzas con $n$ en el denominador es $S=\frac1nX^\top JX=\frac1n(JX)^\top(JX)$.

**Demostración · [Proposición 1.8](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html#mv01-prop-centrar).** (a) $\frac1n\mathbf 1\mathbf 1^\top x=\frac1n(\mathbf 1^\top x)\mathbf 1=\bar x\mathbf 1$. (b) $J^\top=I-\frac1n(\mathbf 1\mathbf 1^\top)^\top=J$. Además $J^2=I-\frac2n\mathbf 1\mathbf 1^\top+\frac1{n^2}\mathbf 1(\mathbf 1^\top\mathbf 1)\mathbf 1^\top=I-\frac2n\mathbf 1\mathbf 1^\top+\frac1n\mathbf 1\mathbf 1^\top=J$, porque $\mathbf 1^\top\mathbf 1=n$. Una matriz simétrica e idempotente es una proyección ortogonal sobre su imagen; la imagen de $J$ es $\mathbf 1^\perp$, pues $\mathbf 1^\top Jx=\mathbf 1^\top x-\mathbf 1^\top x=0$ para todo $x$ y, si $\mathbf 1^\top v=0$, $Jv=v$. (c) $J\mathbf 1=\mathbf 1-\mathbf 1=0$, y $\operatorname{tr}J=n-\frac1n\operatorname{tr}(\mathbf 1\mathbf 1^\top)=n-1$. (d) Por (a), la columna $j$ de $JX$ es $x^j-\bar x_j\mathbf 1$, y por (b), $(JX)^\top(JX)=X^\top J^\top JX=X^\top JX$; el elemento $(j,k)$ de $\frac1n X^\top JX$ es $\frac1n\sum_i(x_{ij}-\bar x_j)(x_{ik}-\bar x_k)$, la covarianza. $\blacksquare$

∎

*Diagrama: **Centrar es proyectar.** En $\mathbb R^n$ la variable $x$ se descompone en su proyección sobre la recta de las constantes, $\bar x\mathbf1$, y la variable centrada $y=x-\bar x\mathbf1$, perpendicular a ella. A la derecha, la matriz $J$ y un ejemplo con la temperatura: media 19,89 °C; La Capital, con 20,2 °C, queda en 0,31.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html#01-diagrama-9))

Centrar **traslada** la nube y no cambia ninguna distancia entre individuos. Cambia las covarianzas con el origen, y por eso la mayoría de los métodos lo exige. **Reducir** (*to scale*) es además dividir cada columna entre su desviación típica $s_j$ (con $n$ en el denominador), y da la tabla $Z$ con $z_{ij}=(x_{ij}-\bar x_j)/s_j$. Cada columna de $Z$ tiene media 0 y varianza 1, y $R=\frac1nZ^\top Z$ es la matriz de correlaciones. Reducir **reescala los ejes**, y por tanto cambia las distancias entre individuos: la euclídea entre filas de $Z$ es exactamente la distancia estandarizada de $X$, $d_M$ con $M=\operatorname{diag}(1/s_j^2)$. La diferencia no es cosmética. Con los datos del país, la inercia (*inertia*: la suma de las varianzas) de la tabla centrada sin reducir es 968 714 pesos al cuadrado y casi toda viene de cuatro indicadores: la lluvia (35,8 %), el ingreso (31,0 %), las horas de sol (24,1 %) y el alquiler (8,1 %). La tabla reducida reparte la misma inercia entre los 15 indicadores a razón de 1 cada uno, 15 en total. Para $Z$ vale en general $\operatorname{tr}R=p$.

Hay tres peldaños: **centrar** traslada, **reducir** reescala cada eje (métrica diagonal) y **blanquear** además gira y reescala hasta que las covarianzas sean la identidad (la métrica de Mahalanobis). Cuál usar es una decisión sobre el problema: con indicadores de unidades sin relación hay que reducir; si importa la dispersión original (kilómetros sobre un mapa), no.

**Con las ciudades.** La temperatura se mide en °C, pero habría podido darse en °F: $x_F=1{,}8\,x_C+32$. Centrar quita el $+32$ y reducir quita el $1{,}8$ (también multiplica la desviación típica), de modo que $Z$ es **la misma** y las distancias estandarizadas no cambian. La euclídea bruta, en cambio, multiplica por $1{,}8^2=3{,}24$ lo que la temperatura aporta al cuadrado de la distancia. Con la temperatura, la mortalidad infantil, el tiempo de viaje y el desempleo, la ciudad más cercana a La Capital es Vista Hermosa con 5,007 si se mide en °C (seguida por Sauces con 5,083 y Tres Ríos con 5,088), y Sauces con 5,299 si se mide en °F (con Vista Hermosa bajando al tercer lugar, 7,690). En **21 de las 60 ciudades** la vecina más cercana cambia al pasar de grados Celsius a Fahrenheit. La de Mahalanobis da Sauces en las dos unidades, porque $\Sigma$ cambia de un modo que compensa exactamente el cambio de escala (el [cap. 3](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html) lo demuestra para todo cambio afín y el ejercicio 8 lo comprueba con números).

*Diagrama: **Las cinco ciudades más cercanas a La Capital** con temperatura, mortalidad infantil, tiempo de viaje y desempleo: euclídea con °C, euclídea con °F y Mahalanobis. Las líneas unen cada ciudad entre columnas: el orden cambia al cambiar de grados en la euclídea y no en la de Mahalanobis.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html#01-diagrama-10))

> **Laboratorio interactivo: Cambia la unidad de la temperatura (°C o °F) y mira cómo se reordenan las ciudades más cercanas con la distancia euclídea, y cómo no con la de Mahalanobis**
>
> Eliges una ciudad, los indicadores que entran en la distancia y la unidad de la temperatura (°C, °F, kelvin o décimas de grado). El mapa del país marca las cinco vecinas euclídeas (numeradas) y las de Mahalanobis (con anillo), y la lectura da las tres listas y el porcentaje que la temperatura aporta a la distancia con la primera vecina. ¿Qué pasa con kelvin, que solo cambia el origen? ¿Y si añades la lluvia, en milímetros?
>
> La distancia euclídea suma los cuadrados de las diferencias tal como vienen en la tabla, así que cambiar los grados cambia cuánto pesa la temperatura. La de Mahalanobis, calculada con la covarianza de los indicadores elegidos, da siempre las mismas vecinas. Toca una ciudad del mapa para ver su nombre. Prueba: deja solo la temperatura y el tiempo de viaje, o agrega la lluvia (en milímetros) y mira cuánto deja de importar la unidad.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html#01-lab-1

> **En la práctica.** **Dónde viven las distancias hoy.** Casi todos los paquetes las calculan con una llamada: `scipy.spatial.distance.cdist` y `pdist` en Python (con `"euclidean"`, `"seuclidean"`, `"mahalanobis"`), `dist()` y `mahalanobis()` en R, y `StandardScaler` de `scikit-learn` para centrar y reducir antes de cualquier modelo. Detectar atípicos con Mahalanobis (los puntos lejos del elipsoide de la nube) es práctica estándar en control de calidad y detección de fraude; los vecinos más cercanos y los conglomerados que segmentan clientes dependen por completo de la métrica.

## Ejercicios

**Ejercicio 1.1** ★☆☆. Dos ciudades tienen, en (temperatura, ingreso en cientos de pesos), los valores $A=(20;\ 30)$ y $B=(26;\ 38)$, y las desviaciones típicas de los dos indicadores en el país son 6 y 10. Calcula la distancia euclídea y la estandarizada entre $A$ y $B$. ¿Cuál de los dos indicadores manda en cada una?

**Pista.** La estandarizada divide cada diferencia entre su desviación típica antes de elevar al cuadrado.

**Solución.** Las diferencias son $6$ y $8$. Euclídea: $\sqrt{36+64}=10$, y manda el ingreso (64 de 100). Estandarizada: $\sqrt{(6/6)^2+(8/10)^2}=\sqrt{1+0{,}64}=1{,}28$, y manda la temperatura (1 de 1,64): al medir en desviaciones típicas, la temperatura se movió una desviación y el ingreso 0,8.

**Ejercicio 1.2** ★☆☆. Clasifica en nominal, ordinal, de intervalo o de razón: (a) el código postal; (b) el nivel educativo; (c) la hora del día; (d) los años de experiencia laboral. ¿Cuáles permiten promediar con sentido?

**Solución.** (a) nominal; (b) ordinal; (c) de intervalo (el cero de la hora es convencional); (d) de razón. Se promedian (c) y (d).

**Ejercicio 1.3** ★☆☆. Sea $x=(3,5,10)^\top$. Calcula $Jx$ con $J=I-\frac13\mathbf 1\mathbf 1^\top$ y comprueba que suma cero y que $J(Jx)=Jx$.

**Solución.** La media es 6, así que $Jx=(-3,-1,4)^\top$, que suma 0. Como la media de $Jx$ es 0, $J(Jx)=Jx-0\cdot\mathbf 1=Jx$, que es la idempotencia $J^2=J$.

**Ejercicio 1.4** ★★☆. Con el ingreso y la esperanza de vida estandarizados ($\rho=0{,}809$), La Capital tiene $z=(2{,}725;\ 1{,}243)$. Calcula su distancia euclídea y la de Mahalanobis al centro. ¿Por qué la de Mahalanobis es mayor?

**Pista.** Usa $d^2=(z_1^2-2\rho z_1z_2+z_2^2)/(1-\rho^2)$.

**Solución.** Euclídea: $\sqrt{2{,}725^2+1{,}243^2}=\sqrt{8{,}970}=2{,}995$. Mahalanobis: el numerador es $7{,}425-2(0{,}809)(2{,}725)(1{,}243)+1{,}545=3{,}489$, el denominador $1-0{,}655=0{,}345$, así que $d^2=10{,}10$ y $d=3{,}18$. En los ejes de la elipse, $a=(z_1+z_2)/\sqrt2=2{,}80$ y $b=(z_1-z_2)/\sqrt2=1{,}05$, y $d^2=a^2/1{,}809+b^2/0{,}191=4{,}33+5{,}77$. Es mayor porque su ingreso es alto para su esperanza de vida: se aleja 1,05 de la diagonal, donde la nube casi no se abre (desviación $\sqrt{0{,}191}=0{,}44$).

**Ejercicio 1.5** ★★☆. Demuestra que si $z_1,z_2$ tienen varianza 1 y correlación $\rho$ con $|\rho|<1$, los valores propios de $R=\begin{pmatrix}1&\rho\\\rho&1\end{pmatrix}$ son $1\pm\rho$ con vectores propios $(1,\pm1)/\sqrt2$, y que el contorno $d_\Sigma=c$ es una elipse de semiejes $c\sqrt{1+\rho}$ y $c\sqrt{1-\rho}$.

**Pista.** Calcula $R(1,1)^\top$ y $R(1,-1)^\top$. El contorno es $\{z:\ z^\top R^{-1}z=c^2\}$ y $R^{-1}$ tiene los mismos vectores propios con valores propios inversos.

**Solución.** $R(1,1)^\top=(1+\rho)(1,1)^\top$ y $R(1,-1)^\top=(1-\rho)(1,-1)^\top$. Con $u_\pm=(1,\pm1)/\sqrt2$ y coordenadas $a=u_+^\top z$, $b=u_-^\top z$, $z^\top R^{-1}z=\frac{a^2}{1+\rho}+\frac{b^2}{1-\rho}$. La igualdad con $c^2$ es la ecuación de una elipse con semiejes $c\sqrt{1+\rho}$ (a lo largo de $u_+$, la diagonal) y $c\sqrt{1-\rho}$ (a lo largo de $u_-$). Con $\rho=0{,}809$ y $c=2$: $2{,}69$ y $0{,}87$, como en la figura.

**Ejercicio 1.6** ★★☆. Prueba que si $M$ es simétrica y semidefinida positiva pero singular, $d_M$ no es una distancia. Da un ejemplo en $\mathbb R^2$.

**Solución.** Si $M$ es singular existe $v\ne0$ con $Mv=0$, y $d_M(x,x+v)^2=v^\top Mv=0$ con $x\ne x+v$: falla la condición (1). Con $M=\operatorname{diag}(1,0)$, los puntos $(0,0)$ y $(0,5)$ están a distancia cero sin ser el mismo.

**Ejercicio 1.7** ★★★. Demuestra que la inercia total de la nube (la media ponderada de los cuadrados de las distancias al centro de gravedad, con pesos $1/n$ y la euclídea) es la traza de la matriz de covarianzas, y que para la tabla reducida $Z$ vale $p$. Comprueba con el país que, sin reducir, la inercia es 968 714 y que los cuatro indicadores de mayor escala aportan casi todo.

**Pista.** $\frac1n\sum_i\|x_i-g\|^2=\frac1n\sum_i\sum_j(x_{ij}-\bar x_j)^2=\sum_j s_j^2$.

**Solución.** Intercambiando las sumas, $\frac1n\sum_i\|x_i-g\|^2=\sum_j\frac1n\sum_i(x_{ij}-\bar x_j)^2=\sum_js_j^2=\operatorname{tr}S$. Para $Z$ cada columna tiene varianza 1, y la traza es $p=15$. Con el país, $\operatorname{tr}S=968\,714$, de los que la lluvia pone $588{,}59^2=346\,434$, el ingreso $548{,}07^2=300\,379$, el sol $483{,}00^2=233\,289$ y el alquiler $280{,}09^2=78\,451$: juntos 958 553, el 99,0 %.

**Ejercicio 1.8** ★★☆. Dos ciudades $A$ y $B$ se miden con (temperatura en °C, ingreso en cientos de pesos) y su diferencia es $x-y=(5;\ 1)$. La covarianza de los dos indicadores en el país es $\Sigma=\begin{pmatrix}4&2\\2&3\end{pmatrix}$. Calcula la distancia euclídea y la de Mahalanobis entre $A$ y $B$ con °C. Repite el cálculo con °F ($x_F=1{,}8x_C+32$, con la covarianza recalculada con los datos en °F) y compara. La demostración para cualquier cambio afín está en el [cap. 3](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html).

**Pista.** En °F la diferencia de temperatura es $1{,}8\cdot5=9$ (el $+32$ se cancela), y la covarianza es $A\Sigma A^\top$ con $A=\operatorname{diag}(1{,}8;\,1)$. Para una matriz $2\times2$, $\Sigma^{-1}=\frac1{\det\Sigma}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$.

**Solución.** Con °C: euclídea al cuadrado $25+1=26$. Como $\det\Sigma=12-4=8$ y $\Sigma^{-1}=\frac18\begin{pmatrix}3&-2\\-2&4\end{pmatrix}$, Mahalanobis al cuadrado $=\frac18(3\cdot25-2\cdot2\cdot5\cdot1+4\cdot1)=\frac{59}8=7{,}375$. Con °F: la diferencia es $(9;\ 1)$, la euclídea al cuadrado es $81+1=82$ (cambió) y $\Sigma'=\begin{pmatrix}12{,}96&3{,}6\\3{,}6&3\end{pmatrix}$, con $\det\Sigma'=25{,}92$, así que Mahalanobis al cuadrado $=\frac1{25{,}92}(3\cdot81-2\cdot3{,}6\cdot9\cdot1+12{,}96\cdot1)=\frac{191{,}16}{25{,}92}=7{,}375$ (no cambió). Por eso, en las 60 ciudades, solo la euclídea reordena a las vecinas.

## Con la IA

### Prompt para la IA: Elige la distancia para mis datos

```
Te paso la lista de mis variables con su unidad y su escala de medida (nominal, ordinal, de intervalo o de razón) y qué quiero hacer con la tabla (agrupar clientes, comparar sucursales, detectar atípicos). Dime, en este orden: qué variables hay que recodificar o dejar fuera de una distancia numérica, si conviene centrar y reducir o conservar las unidades y por qué, si las variables están correlacionadas de forma que convenga Mahalanobis, y qué distancia usarías para cada una de las tres tareas. Después dame el código con `scipy.spatial.distance.cdist` y una forma de comprobar que la elección importa, comparando las vecinas más cercanas de cinco individuos con dos distancias distintas.
```

## La idea clave

Una tabla se lee como una nube de puntos y el resultado depende de la distancia: la euclídea deja mandar a los indicadores de mayor escala; la estandarizada da a todos el mismo peso; la de Mahalanobis, $d_\Sigma=\sqrt{(x-y)^\top\Sigma^{-1}(x-y)}$, es una distancia porque $\Sigma^{-1}$ es definida positiva y equivale a blanquear la nube; la χ² es una euclídea ponderada por los inversos de las masas. Centrar es proyectar con $J=I-\frac1n\mathbf1\mathbf1^\top$ y no cambia distancias; reducir sí. En el país, La Capital se parece a Vista Hermosa con los datos crudos y a Sauces con los estandarizados o con Mahalanobis.

*Antes de cualquier método hay que decidir la distancia, y esa decisión cambia el resultado.*

## Pruébate

### Pruébate

- **¿Qué operaciones permite la escala de intervalo que no permite la ordinal?**
  Respuesta: Las diferencias y el promedio. No permite el cociente: el cero de la escala es una convención (por eso 40 °C no es «el doble» de 20 °C).
- **¿Por qué hay que pedir que $M$ sea definida positiva para que $d_M$ sea una distancia?**
  Respuesta: Para que $d_M(x,y)=0$ implique $x=y$ (la condición 1) y para poder escribir $M=A^\top A$ con $A$ invertible, de donde sale la desigualdad triangular de la norma euclídea.
- **¿Por qué la χ² divide entre las masas de las columnas?**
  Respuesta: Para que una diferencia en una columna rara pese más que la misma diferencia en una columna frecuente. En el ejemplo, el metro, con 4,9 % del país, aporta el 79,7 % de la distancia entre La Capital y Cardonal.
- **¿Por qué centrar es una proyección?**
  Respuesta: Porque $J=I-\frac1n\mathbf1\mathbf1^\top$ es simétrica e idempotente y quita de cada variable su componente sobre las constantes.
- **¿Por qué dos ciudades cambian de vecina más cercana al pasar de °C a °F con la euclídea y no con la de Mahalanobis?**
  Respuesta: Porque en °F la temperatura pesa $1{,}8^2$ veces más en la suma de cuadrados; Mahalanobis recalcula $\Sigma$ con los datos transformados y compensa exactamente.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué distancias se usan cuando se mezclan variables numéricas y categóricas en la misma tabla?
   Pista: busca «Gower distance mixed data».
2. ¿Qué pasa con las distancias euclídeas cuando hay muchísimas variables, y por qué los vecinos «dejan de ser vecinos»?
   Pista: busca «curse of dimensionality distance concentration».
3. ¿Cómo se calcula una distancia de Mahalanobis robusta cuando hay valores atípicos que contaminan la covarianza?
   Pista: busca «minimum covariance determinant robust Mahalanobis».
4. ¿Qué otras distancias entre perfiles o distribuciones existen (Hellinger, Jensen-Shannon) y en qué se parecen a la χ²?
   Pista: busca «Hellinger distance versus chi-square distance correspondence analysis».

## Para saber más

### Para saber más

- [Mahalanobis distance](https://en.wikipedia.org/wiki/Mahalanobis_distance) · definición, propiedades y usos, en inglés
- [Level of measurement](https://en.wikipedia.org/wiki/Level_of_measurement) · las cuatro escalas de Stevens y sus críticas, en inglés
- [Whitening transformation](https://en.wikipedia.org/wiki/Whitening_transformation) · el blanqueo de la nube de la sección de Mahalanobis, en inglés
- [Centering matrix](https://en.wikipedia.org/wiki/Centering_matrix) · la matriz J de la sección de centrar, en inglés
- [Correspondence analysis](https://en.wikipedia.org/wiki/Correspondence_analysis) · la distancia χ² en su método, en inglés
- [Jean-Paul Benzécri](https://en.wikipedia.org/wiki/Jean-Paul_Benz%C3%A9cri) · biografía del fundador de la escuela francesa, en inglés
- [scipy.spatial.distance](https://docs.scipy.org/doc/scipy/reference/spatial.distance.html) · todas las distancias que ofrece SciPy, con sus fórmulas
- [StandardScaler](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.StandardScaler.html) · centrar y reducir en scikit-learn
- [FactoMineR](http://factominer.free.fr/) · el paquete de R de la escuela francesa, con tutoriales
