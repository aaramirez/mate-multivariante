# Análisis multivariante

> La tabla de datos como dos nubes de puntos: distancias, el análisis general por descomposición en valores singulares, invarianza y geometrías de Klein, componentes principales, subespacios de Grassmann, análisis factorial, correspondencias simples y múltiples, conglomerados, discriminante, correlación canónica y escalamiento multidimensional.

Autor: Alexander A. Ramírez M.. Licencia: CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es). Sitio: https://aaramirez.github.io/mate-multivariante/

---

# Tabla de contenido

*Los 11 capítulos con sus secciones y sus laboratorios.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-multivariante/temario.html.

El material de Matemática está en proceso de curado: puede tener errores.

## Parte 1 · La tabla de datos como geometría

Individuos y variables como dos nubes de puntos, las distancias que las miden y el ajuste que comparten todos los métodos.

### 01. Introducción al análisis de datos: tablas, escalas y distancias

Qué tipos de tablas hay, cómo se miden las variables y qué distancia tiene sentido para cada una.

- Reseña histórica: de Pearson y Hotelling a Benzécri
- Clasificación de los métodos multivariantes: describir, reducir, agrupar, explicar
- Medición y escalas: nominal, ordinal, de intervalo y de razón
- Tablas de datos: individuos × variables, contingencias y disimilitudes
- Distancias: euclídea, ponderada, de Mahalanobis y χ²
- Centrar y reducir: la métrica cambia la geometría

**Laboratorios**

- Cambia la unidad de la temperatura (°C o °F) y mira cómo se reordenan las ciudades más cercanas con la distancia euclídea, y cómo no con la de Mahalanobis
- Las elipses de Mahalanobis: mueve la correlación de dos indicadores y mira qué ciudades quedan a la misma distancia del centro
- La distancia χ² paso a paso: escribe dos filas de la tabla de transporte y mira los perfiles, los pesos de cada columna y la distancia que resulta
- Clasifica las escalas: arrastra cada indicador de las ciudades a nominal, ordinal, de intervalo o de razón y mira qué operaciones permite cada una (orden, promedio, cociente)

**Prácticas**

- Calcula en Python con `scipy.spatial.distance.cdist` las distancias euclídea, estandarizada y de Mahalanobis entre las ciudades. Qué observar: que la ciudad más parecida a cada una cambia según la métrica

**La idea clave:** Antes de cualquier método hay que decidir la distancia, y esa decisión cambia el resultado.

### 02. El análisis general: ajustes en Rᵖ y en Rⁿ

El problema común a todos los métodos factoriales: el subespacio que mejor ajusta una nube, resuelto con la descomposición en valores singulares.

- Las dos nubes: individuos en Rᵖ y variables en Rⁿ
- Ajuste de la nube de individuos: maximizar la inercia proyectada
- Ajuste de la nube de variables
- Relación entre los dos ajustes: las fórmulas de transición
- Reconstitución de los datos y el teorema de Eckart-Young
- Contribuciones y calidad de representación
- El análisis general ponderado: métricas y pesos

**Laboratorios**

- Gira una recta por la nube en 2D y mira cómo la inercia proyectada llega a su máximo en el primer vector singular
- Reconstruye la tabla con 1, 2, 3… factores y mira cómo baja el error de reconstrucción
- Las fórmulas de transición: mueve un individuo de la nube y mira cómo se recalculan las coordenadas de las variables, y al revés
- Pesos y métricas: da más peso a las ciudades grandes y mira cómo gira el primer eje del análisis ponderado

**Prácticas**

- Con `numpy.linalg.svd`, reconstruye la tabla de ciudades con rango k y compara el error de Frobenius con la suma de los valores singulares descartados al cuadrado. Qué observar: que coinciden exactamente, como dice Eckart-Young

**La idea clave:** Todos los métodos factoriales resuelven el mismo problema: proyectar una nube ponderada sobre el subespacio de máxima inercia.

### 03. Grupos de transformaciones y geometrías de Klein en estadística

Qué propiedades de los datos sobreviven a cambiar de unidades o de origen, y por qué eso decide el método.

- Acciones de grupos, órbitas y estabilizadores
- El programa de Erlangen: una geometría es lo que un grupo deja invariante
- Transformaciones afines y la geometría afín de una nube de datos
- El operador de covarianza y cómo se transforma
- Formas bilineales y productos internos afines: la métrica de Mahalanobis como invariante
- Métodos invariantes: qué cambia al centrar, al reducir y al rotar

**Laboratorios**

- Aplica a la nube una traslación, una rotación, un cambio de escala o una transformación afín, y mira qué cantidades se conservan
- La órbita de una nube bajo el grupo afín: mira todas las nubes que tienen la misma distancia de Mahalanobis
- Clasifica los invariantes: arrastra media, varianza, correlación, distancia euclídea y de Mahalanobis al grupo de transformaciones que las conserva y compruébalo con una transformación al azar
- El operador de covarianza transformado: aplica una matriz A a la nube y mira cómo la elipse de covarianza se vuelve la de A Σ Aᵀ, paso a paso

**Prácticas**

- Con SymPy, verifica que la distancia de Mahalanobis es invariante ante x ↦ Ax + b con A invertible, y que la euclídea no lo es. Qué observar: que la covarianza se transforma como AΣAᵀ y eso compensa exactamente el cambio

**La idea clave:** Un método estadístico hereda la geometría del grupo de transformaciones ante el cual es invariante.

## Parte 2 · Reducir la dimensión

Encontrar los pocos ejes que resumen muchas variables, sean numéricas o categóricas.

### 04. Análisis de componentes principales

El plano que mejor muestra la nube de ciudades y el círculo que muestra cómo se relacionan los indicadores.

- El enfoque geométrico de Pearson (1901) y el estadístico de Hotelling (1933)
- Ajuste de la nube de individuos y de la nube de variables
- Propiedades estadísticas: valores propios, varianza explicada y correlaciones con los ejes
- Auxiliares para la interpretación: contribuciones, cosenos cuadrados y el círculo de correlaciones
- Selección del número de componentes: el codo, Kaiser y el análisis paralelo
- Variables e individuos suplementarios
- Variables cualitativas suplementarias y los valores test

**Laboratorios**

- La nube de ciudades en 3D: gira el plano de proyección hasta que la inercia proyectada sea máxima y compáralo con el primer plano principal
- El círculo de correlaciones: activa y desactiva indicadores y mira cómo se reacomodan las flechas
- El análisis paralelo: compara los valores propios de las ciudades con los de cien tablas al azar del mismo tamaño y mira cuántos componentes quedan por encima
- Una ciudad suplementaria: agrégala sin recalcular los ejes y mira dónde cae en el plano principal
- Con o sin reducir: haz el análisis sobre covarianzas y sobre correlaciones y mira cómo el indicador de mayor escala se adueña del primer eje

**Prácticas**

- Corre el ACP con `sklearn.decomposition.PCA` sobre datos estandarizados y con `FactoMineR::PCA` en R. Qué observar: que los valores propios coinciden y que el signo de los ejes puede salir invertido sin cambiar la interpretación

**La idea clave:** Las componentes principales son los ejes de inercia máxima de la nube, y sus valores propios dicen cuánta inercia guarda cada uno.

### 05. Componentes principales multidimensionales y la variedad de Grassmann

Ver el ACP no como una sucesión de ejes sino como la elección del mejor k-plano entre todos los posibles.

- Componentes principales en R²: la elipse de dispersión
- Dispersión multidimensional: el mejor k-plano en Rᵖ
- La variedad de Grassmann: el espacio de todos los k-planos
- La inercia como función sobre la Grassmanniana y sus puntos críticos
- Ángulos principales entre subespacios y la estabilidad de un plano principal
- Cuando dos valores propios casi coinciden: el plano es estable, los ejes no

**Laboratorios**

- Mueve un plano por la esfera de direcciones en R³ y mira la inercia proyectada como un paisaje con su máximo
- Remuestrea las ciudades y mira cómo bailan los ejes cuando λ₂ ≈ λ₃ mientras el plano casi no se mueve
- Ángulos principales: gira dos planos en R³ y mira los ángulos principales entre ellos y su distancia en la Grassmanniana
- La elipse de dispersión en R²: mueve la correlación y las varianzas y mira cómo los ejes de la elipse son los vectores propios, y cómo quedan indeterminados cuando la elipse se vuelve un círculo

**Prácticas**

- Con `scipy.linalg.subspace_angles`, compara los planos principales de muestras *bootstrap* de las ciudades. Qué observar: que los ángulos entre planos son pequeños aunque los ejes individuales cambien mucho

**La idea clave:** Lo que el ACP estima con firmeza es un subespacio, no cada eje por separado.

### 06. El modelo de análisis factorial

Suponer que unos pocos factores latentes generan las correlaciones observadas, y en qué se diferencia del ACP.

- El modelo: variables = cargas × factores + error específico
- Comunalidades y unicidades
- La indeterminación por rotación
- Estimación: factores principales y máxima verosimilitud
- Rotaciones varimax y oblicuas
- ACP frente a análisis factorial: describir o modelar

**Laboratorios**

- Gira los ejes factoriales a mano y mira cómo varimax busca que cada indicador cargue en un solo factor
- Mueve la unicidad de un indicador y mira cómo el ACP y el análisis factorial le asignan cargas distintas
- La indeterminación por rotación: rota las cargas y mira que la matriz reconstruida ΛΛᵀ + Ψ no cambia
- Factores principales paso a paso: mira cada iteración reemplazar la diagonal de la matriz de correlaciones por las comunalidades hasta converger
- Varimax contra una rotación oblicua: deja que los factores se correlacionen y mira si la estructura de las cargas se simplifica

**Prácticas**

- Ajusta un modelo de dos factores con `sklearn.decomposition.FactorAnalysis(rotation='varimax')` y con `factanal` en R. Qué observar: que las cargas rotadas son más fáciles de nombrar que las componentes principales

**La idea clave:** El análisis factorial modela las correlaciones con causas latentes; la rotación no cambia el ajuste, solo la lectura.

### 07. Análisis de correspondencias binarias

El mapa de una tabla de contingencia: ciudades y medios de transporte en el mismo plano.

- El análisis general ponderado aplicado a una tabla de frecuencias
- Perfiles fila, perfiles columna y sus nubes de puntos
- La distancia χ² y la propiedad de equivalencia distribucional
- La inercia total es la χ² de Pearson dividida por n
- Análisis en Rᵖ y en Rⁿ, la relación entre los ajustes y la representación simultánea
- Reconstitución de la tabla, calidad de representación y contribuciones

**Laboratorios**

- Une dos columnas con el mismo perfil y mira que el mapa no cambia: la equivalencia distribucional en vivo
- Cambia las frecuencias de una ciudad y mira cómo se mueve en el mapa respecto de los medios de transporte
- Inercia y χ²: lleva la tabla hacia la independencia y mira bajar a la vez la inercia total y la χ² de Pearson dividida por n
- Perfiles en el triángulo: con tres medios de transporte, cada ciudad es un punto de un triángulo; mueve sus frecuencias y mira que el centro de gravedad es el perfil medio

**Prácticas**

- Calcula el análisis de correspondencias a mano con NumPy (SVD de la matriz de residuos estandarizados) y compáralo con `prince.CA` o `FactoMineR::CA`. Qué observar: que la inercia total por n es el estadístico χ² de la tabla

**La idea clave:** El análisis de correspondencias descompone la χ² de una tabla en ejes, y la distancia χ² hace que agrupar categorías iguales no cambie nada.

### 08. Análisis de correspondencias múltiples

Muchas variables categóricas a la vez: la tabla disyuntiva completa y la tabla de Burt.

- De una tabla de contingencia a una encuesta con muchas preguntas
- La tabla disyuntiva completa y la tabla de Burt
- El análisis de correspondencias múltiples como un análisis general ponderado
- Inercia de cada pregunta y de cada modalidad
- Modalidades raras y la corrección de las tasas de inercia

**Laboratorios**

- Agrega preguntas a la encuesta y mira cómo cada modalidad se coloca en el plano y arrastra a los individuos que la eligieron
- Haz rara una modalidad y mira en qué eje crece su contribución: nunca en el primero, y el metro casi se lleva un eje tardío
- De la tabla disyuntiva completa a la de Burt: marca las respuestas de cinco encuestados y mira cómo se arman las dos tablas, celda por celda
- La corrección de las tasas de inercia: mira las tasas brutas y corregidas lado a lado y por qué las brutas subestiman lo que explica el primer eje

**Prácticas**

- Corre `prince.MCA` o `FactoMineR::MCA` sobre una encuesta con cinco preguntas categóricas. Qué observar: que las primeras tasas de inercia son bajas y por qué la corrección de Benzécri las hace más legibles

**La idea clave:** Las correspondencias múltiples tratan cada modalidad como una variable indicadora y vuelven al mismo ajuste de siempre.

## Parte 3 · Agrupar, separar y relacionar

Formar grupos de individuos, encontrar los ejes que los separan y relacionar dos conjuntos de variables.

### 09. Análisis de conglomerados

Formar grupos de ciudades parecidas: particiones, jerarquías y el método de Ward.

- Particiones y jerarquías
- Distancias y similaridades, también para datos binarios y mixtos
- El análisis de conglomerados y el análisis factorial: usar los ejes para agrupar
- Construcción ascendente de jerarquías: enlace simple, completo y promedio
- El teorema de Huygens: inercia total = inercia entre + inercia dentro
- El método de Ward y por qué minimiza la pérdida de inercia entre grupos
- Particiones por k-medias y la consolidación de la jerarquía

**Laboratorios**

- El dendrograma que se corta: mueve la altura de corte y mira los grupos de ciudades en el plano principal
- Enlace simple, completo y Ward sobre la misma nube: mira el efecto cadena del enlace simple
- Huygens en vivo: arrastra ciudades de un grupo a otro y mira cómo la inercia entre y la inercia dentro se reparten una inercia total que no cambia
- k-medias paso a paso: asigna, recalcula los centros y repite; cambia la semilla inicial y mira que puede terminar en otra partición

**Prácticas**

- Con `scipy.cluster.hierarchy.linkage(method='ward')` y `sklearn.cluster.KMeans`, agrupa las ciudades y verifica el teorema de Huygens sumando las inercias. Qué observar: que la inercia total es constante y la de dentro baja al subir k

**La idea clave:** Agrupar es repartir la inercia: lo que se gana entre grupos se pierde dentro, y Ward elige la fusión que menos pierde.

### 10. Análisis discriminante y comparación de grupos

Los ejes que mejor separan grupos conocidos, y la prueba de que los grupos difieren.

- El problema: ciudades del norte y del sur, ¿qué indicadores las separan?
- El discriminante lineal de Fisher: maximizar el cociente entre y dentro
- Valores propios de W⁻¹B y ejes canónicos
- Regla de clasificación y su relación con la normal con covarianzas iguales
- Comparar grupos: la T² de Hotelling y el MANOVA en este contexto (desarrollados en Modelos lineales)
- Tasas de error aparente y por validación cruzada

**Laboratorios**

- Gira una recta por dos nubes de colores y mira el cociente de Fisher llegar a su máximo
- Mueve las covarianzas de los grupos y mira cuándo la frontera lineal deja de ser buena
- Error aparente contra validación cruzada: quita una ciudad, reajusta y clasifícala; agrega indicadores y mira cómo se separan las dos tasas de error
- Tres regiones: mira los dos ejes canónicos de W⁻¹B y cómo separan las tres nubes en el plano

**Prácticas**

- Ajusta `sklearn.discriminant_analysis.LinearDiscriminantAnalysis` y `MASS::lda` en R sobre los grupos de ciudades y compara la tasa de error aparente con la de validación cruzada. Qué observar: que la aparente es optimista

**La idea clave:** El discriminante de Fisher busca la dirección donde los grupos están lejos en relación con su dispersión interna.

### 11. Correlación canónica y escalamiento multidimensional

Relacionar dos bloques de variables, y reconstruir un mapa a partir de solo las distancias.

- Dos bloques: indicadores de clima e indicadores de salud
- Correlaciones canónicas y variables canónicas como valores singulares
- Pruebas sobre las correlaciones canónicas
- Escalamiento multidimensional clásico: de las distancias a las coordenadas (Torgerson)
- Escalamiento métrico y no métrico: el *stress*
- Todo es el mismo ajuste: ACP, correspondencias, canónica y escalamiento

**Laboratorios**

- Mueve la correlación entre los dos bloques y mira cómo se alinean las primeras variables canónicas
- Solo con la tabla de distancias por carretera entre ciudades, reconstruye el mapa y mira cómo aparece girado o reflejado
- Torgerson paso a paso: el doble centrado de la matriz de distancias al cuadrado, sus valores propios y las coordenadas que salen
- El *stress* a mano: mueve los puntos del mapa y mira cómo baja el *stress* del escalamiento no métrico, y cómo puedes quedar atrapado en un mínimo local

**Prácticas**

- Con `sklearn.cross_decomposition.CCA` y `sklearn.manifold.MDS`, o con `cancor` y `cmdscale` en R, calcula las correlaciones canónicas y un mapa de escalamiento. Qué observar: que el escalamiento clásico con distancias euclídeas reproduce el ACP

**La idea clave:** Las técnicas multivariantes son variaciones de una sola idea: una descomposición en valores singulares con la métrica y los pesos adecuados.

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

---

# Análisis de componentes principales

*Quince indicadores de sesenta ciudades no caben en una hoja, pero casi todo cabe en un plano: los dos primeros ejes guardan el $78{,}34\,\%$ de la inercia de la nube. El eje 1 es el **desarrollo** (la canasta, el ingreso, los médicos y el alquiler suben juntos; la informalidad y el desempleo bajan) y el eje 2 es el **clima**, de norte a sur. Este capítulo demuestra por qué los ejes de inercia máxima son los vectores propios de la matriz de correlaciones (Pearson, que minimiza distancias, y Hotelling, que maximiza varianzas, llegan al mismo lugar), que la varianza de cada componente es su valor propio, que la correlación de un indicador con un eje es $\sqrt{\lambda_k}\,u_{jk}$ (y por eso todas las flechas caen dentro del círculo), y cómo decidir cuántos ejes valen la pena: el tercer valor propio, $1{,}2849$, pasa el criterio de Kaiser y no pasa el análisis paralelo. Al final se ubican en el plano ciudades y variables que no participaron en el cálculo y se mide, con el valor test, cuánto se aparta cada región de lo que daría el azar.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html.

El material de Matemática está en proceso de curado: puede tener errores.

En el [cap. 2](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html) se vio que toda tabla produce dos nubes y que el mejor plano para mirarlas sale de una descomposición en valores singulares (SVD, *singular value decomposition*). Aquí se aplica al caso más usado: una tabla de **medidas** (60 ciudades por 15 indicadores) con la métrica euclídea sobre variables centradas y reducidas. El método es el **análisis de componentes principales** (ACP, *principal component analysis*, PCA), y este capítulo es su dueño: cómo se interpreta, cuántos ejes se conservan y cómo se ubica lo que no participó en el cálculo. Lo del [cap. 1](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html) (la tabla $Z$, la matriz $R$) y del cap. 2 (valores propios, fórmulas de transición, Eckart-Young, contribuciones y $\cos^2$) se usa y se enlaza.

Se usan las convenciones del curso: la tabla $X$ de $n=60$ ciudades por $p=15$ indicadores se centra y se reduce con pesos $1/n$ y queda $Z$; la matriz de correlaciones es $R=Z^\top Z/n$ y su traza vale $p=15$. Si $R=U\Lambda U^\top$ es su descomposición espectral, $\lambda_1\ge\lambda_2\ge\cdots$ son los valores propios y las columnas $u_1,u_2,\dots$ de $U$ son los **ejes** (vectores propios de norma 1). Se llama $F_{ik}=z_i^\top u_k$ a la **coordenada** de la ciudad $i$ en el eje $k$ y $G_{jk}=\sqrt{\lambda_k}\,u_{jk}$ a la del indicador $j$.

*Diagrama: **El ACP en cinco pasos.** De la tabla de $60\times15$ a $Z$, a la matriz de correlaciones $R$, a sus valores y vectores propios ($8{,}4533$; $3{,}2971$; $1{,}2849$…) y a las coordenadas de las ciudades y de los indicadores. A la derecha, lo que sale de cada paso y las cinco reglas para decidir cuántos ejes conservar, con lo que da cada una en las ciudades.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#04-diagrama-1))

## El enfoque geométrico de Pearson (1901) y el estadístico de Hotelling (1933)

> **Imagínalo así.** Resumir a un grupo de personas con una sola medida es elegir una de muchas maneras posibles, y la buena es la que **conserva las diferencias**: un resumen que pone a todos iguales no sirve. Elegir el eje donde los puntos quedan más separados o el eje al que están más cerca parece distinto; este capítulo prueba que es lo mismo.

Karl Pearson, en 1901, buscó la **recta (y el plano) de ajuste más cercano** a un conjunto de puntos: la que minimiza la suma de las distancias al cuadrado de los puntos a ella. Harold Hotelling, en 1933, partió de otra idea, la estadística: construir variables nuevas, sin correlación entre sí, que **acumulen la mayor varianza posible**. Los dos nombres del mismo método se explican con Pitágoras. Con dos indicadores ya se ve: el ingreso y el alquiler estandarizados de las 60 ciudades tienen correlación $r=0{,}8576$ y la nube es una elipse alargada a lo largo de la diagonal.

*Diagrama: **Dos indicadores, un eje.** El ingreso y el alquiler estandarizados de las 60 ciudades. El primer eje principal es la diagonal; su valor propio es $1+r=1{,}8576$ y el del segundo, $1-r=0{,}1424$. Para La Capital se dibuja su proyección sobre el eje y las dos distancias del teorema de Pitágoras. Pearson minimiza la parte que se queda fuera del eje (la distancia en rojo); Hotelling maximiza la que cae sobre él (la sombra en verde).* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#04-diagrama-2))

**Proposición 4.1** (Pearson y Hotelling coinciden). Sea $Z$ la tabla centrada con pesos $1/n$ y $u\in\mathbb R^p$ un vector de norma 1. Se llama $a(u)=\frac1n\sum_i(z_i^\top u)^2$ a la inercia proyectada sobre la recta de $u$ y $d(u)=\frac1n\sum_i\|z_i-(z_i^\top u)u\|^2$ a la inercia que queda fuera de ella. Entonces

$$
\begin{aligned}a(u)&=u^\top Ru,\\ a(u)+d(u)&=\frac1n\sum_i\|z_i\|^2\\&=\operatorname{tr}R=p .\end{aligned}\tag{4.1}
$$

La segunda igualdad vale para todo $u$. En consecuencia, minimizar $d(u)$ (Pearson) y maximizar $a(u)=u^\top Ru$ (Hotelling) son el mismo problema, y su solución es el vector propio $u_1$ de $R$ con el mayor valor propio, con $a(u_1)=\lambda_1$.

**Demostración · [Proposición 4.1](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#mv04-prop-pearson-hotelling).** Para cada punto, el vector $z_i$ se descompone en su parte sobre la recta, $(z_i^\top u)u$, y su parte perpendicular $z_i-(z_i^\top u)u$, que son ortogonales porque $u^\top\bigl(z_i-(z_i^\top u)u\bigr)=z_i^\top u-z_i^\top u\,\|u\|^2=0$. Por Pitágoras, $\|z_i\|^2=(z_i^\top u)^2+\|z_i-(z_i^\top u)u\|^2$. Se promedia sobre $i$: el primer sumando da $a(u)$ y el segundo $d(u)$, y el promedio de $\|z_i\|^2$ no depende de $u$. Es la traza de $R$, porque $\frac1n\sum_i\|z_i\|^2=\operatorname{tr}\bigl(\frac1nZ^\top Z\bigr)$. Además $a(u)=\frac1n\sum_iu^\top z_iz_i^\top u=u^\top\bigl(\frac1nZ^\top Z\bigr)u=u^\top Ru$. Como $a+d=p$ es constante, $d$ es mínimo exactamente donde $a$ es máximo. Que el máximo de $u^\top Ru$ con $\|u\|=1$ es $\lambda_1$ y se alcanza en $u_1$ se demostró en el [cap. 2](https://aaramirez.github.io/mate-multivariante/02-analisis-general.html) (con multiplicadores de Lagrange y con el teorema espectral). $\blacksquare$

∎

Con dos indicadores todo se calcula a mano. Si $R=\begin{pmatrix}1&r\\r&1\end{pmatrix}$, el polinomio característico es $(1-\lambda)^2-r^2$ y los valores propios son $1\pm r$, con ejes $(1,1)/\sqrt2$ y $(1,-1)/\sqrt2$: la diagonal y su perpendicular, sea cual sea $r>0$. El eje 1 guarda $(1+r)/2=92{,}9\,\%$ de la inercia y es un promedio de los dos indicadores. Con 15 indicadores la idea es la misma: **un eje es una combinación de indicadores, la que más separa a las ciudades**; el eje 2 es, entre las direcciones perpendiculares al 1, la de mayor inercia, y así sucesivamente.

## Ajuste de la nube de individuos y de la nube de variables

> **Imagínalo así.** Una nube de mosquitos que no se puede mirar de frente se fotografía buscando el ángulo desde el cual su sombra sobre la pared es lo más ancha posible: es donde menos puntos se encima.

La nube de **individuos** son las 60 ciudades como puntos $z_i\in\mathbb R^{15}$, con su centro de gravedad en el origen y una inercia total de $p=15$. El plano de mejor ajuste es el generado por $u_1$ y $u_2$ y guarda $\lambda_1+\lambda_2=8{,}4533+3{,}2971=11{,}7504$, el $78{,}34\,\%$. Que ese sea el mejor plano entre todos es el resultado de Ky Fan del [cap. 5](https://aaramirez.github.io/mate-multivariante/05-componentes-multidimensionales.html). Cada ciudad se dibuja con sus coordenadas $(F_{i1},F_{i2})$.

> **Laboratorio interactivo: La nube de ciudades en 3D: gira el plano de proyección hasta que la inercia proyectada sea máxima y compáralo con el primer plano principal**
>
> La nube de las 60 ciudades en las tres primeras coordenadas principales (que guardan $13{,}0352$ de la inercia de 15) está en un cubo que se gira arrastrando. Un disco semitransparente es el plano de proyección: sus dos deslizadores mueven la dirección de su normal. A la derecha se ve la sombra de la nube sobre ese plano, y la lectura da la inercia proyectada, en puntos y en porcentaje del total. ¿Cuánto vale la inercia en un plano al azar? ¿Con qué dirección de la normal se llega a $78{,}34\,\%$ y por qué ninguna otra pasa de ahí?
>
> Arrastra la nube para girarla (o usa los dos deslizadores de la vista). El disco es el plano de proyección; sus dos deslizadores mueven su normal. A la derecha se ve lo que queda al proyectar. Toca o pasa el ratón por un punto para ver la ciudad. Meta: pasar de 78 %.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#04-lab-1

La nube de **variables** vive en $\mathbb R^{60}$, donde cada indicador estandarizado $z^j$ es un vector de norma 1 con el producto escalar $\frac1n\langle a,b\rangle$: el coseno del ángulo entre dos indicadores es su correlación (cap. 1) y todos caen sobre una esfera. Su ajuste da los mismos valores propios, con ejes unitarios $b_k=Zu_k/\sqrt{\lambda_k}$ para ese producto escalar (el $v_k=b_k/\sqrt n$ del cap. 2 tiene norma euclídea 1) y coordenadas $G_{jk}=\sqrt{\lambda_k}\,u_{jk}$. Las **fórmulas de transición** del cap. 2 ($F_{ik}=\frac{1}{\sqrt{\lambda_k}}\sum_jz_{ij}G_{jk}$) hacen que un indicador quede del lado de las ciudades que lo tienen alto.

*Diagrama: **Qué se calcula con qué.** Las coordenadas de las ciudades son $F=ZU$ (de $60\times3$) y las correlaciones de los indicadores con los ejes son $G=U\Lambda^{1/2}$ (de $15\times3$). La misma $U$ hace los dos trabajos: por eso las dos nubes se leen juntas. Debajo, las filas de La Capital ($7{,}968$; $2{,}078$; $-0{,}348$) y de la canasta ($0{,}950$; $0{,}092$; $0{,}009$).* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#04-diagrama-7))

**Lo que muestra el plano.** El eje 1, que guarda el $56{,}36\,\%$, ordena las ciudades de las más desarrolladas (a la derecha: La Capital en $7{,}968$, Vista Hermosa en $7{,}042$) a las menos (a la izquierda: las del Norte, con promedio $-1{,}726$ en el eje 1). El eje 2, que guarda el $21{,}98\,\%$, las ordena del clima cálido y seco (arriba: Dunas en $3{,}128$) al fresco y lluvioso (abajo: Ventisca en $-2{,}401$). Los centros de gravedad de las regiones son Norte $(-1{,}726;\ 1{,}718)$, Centro $(1{,}195;\ 0{,}338)$ y Sur $(0{,}531;\ -2{,}056)$: el clima las separa de arriba abajo y el desarrollo las separa menos. Es la **geografía del país**, recuperada sin que el análisis supiera dónde estaban las ciudades: la coordenada $y$ (de sur a norte) tiene correlación $0{,}880$ con el eje 2.

*Diagrama: **El primer plano principal de las 60 ciudades.** El eje 1 (desarrollo, $56{,}4\,\%$) en el horizontal y el eje 2 (clima, $22{,}0\,\%$) en el vertical, con las ciudades coloreadas por región (Norte rojo, Centro azul, Sur verde) y el centro de gravedad de cada región. A la derecha, la inercia del plano y su peor caso: Valle Sereno, una ciudad cercana al promedio, queda casi en el origen y su posición dice muy poco.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#04-diagrama-3))

## Propiedades estadísticas: valores propios, varianza explicada y correlaciones con los ejes

> **Imagínalo así.** Un jurado de quince jueces repite opiniones. El ACP fabrica jurados nuevos, cada uno una mezcla de los quince, que **no se repiten entre sí** (sus notas no están correlacionadas) y van de mayor a menor capacidad de distinguir a los concursantes: esa capacidad es el valor propio.

La **componente principal** (*principal component*) $k$ es la variable nueva $C_k=Zu_k\in\mathbb R^n$, la lista de las coordenadas $F_{1k},\dots,F_{nk}$ de las 60 ciudades en el eje $k$. Sus propiedades se demuestran en pocas líneas.

**Proposición 4.2** (la varianza de una componente es su valor propio). Las componentes $C_k=Zu_k$ tienen media 0 y covarianzas

$$
\frac1n\,C_k^\top C_l=u_k^\top R\,u_l=\lambda_k\,\delta_{kl},\tag{4.2}
$$

es decir, $\operatorname{Var}(C_k)=\lambda_k$ y componentes distintas no están correlacionadas. La suma de las varianzas de las $p$ componentes es $\sum_k\lambda_k=\operatorname{tr}R=p$: la varianza total de los indicadores estandarizados, que es la inercia de la nube.

**Demostración · [Proposición 4.2](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#mv04-prop-varianza).** La media de $C_k$ es $\frac1n\mathbf 1^\top Zu_k=0$ porque las columnas de $Z$ tienen media 0. El producto $\frac1nC_k^\top C_l=\frac1nu_k^\top Z^\top Zu_l=u_k^\top Ru_l$. Como $Ru_l=\lambda_lu_l$ y los vectores propios de una matriz simétrica son ortonormales, $u_k^\top Ru_l=\lambda_lu_k^\top u_l=\lambda_l\delta_{kl}$. La traza de $R$ es la suma de sus valores propios (es invariante por el cambio de base ortonormal $R=U\Lambda U^\top$, porque $\operatorname{tr}(U\Lambda U^\top)=\operatorname{tr}(\Lambda U^\top U)$) y, por ser $R$ una matriz de correlaciones, cada entrada diagonal vale 1, luego $\operatorname{tr}R=p$. $\blacksquare$

∎

Por eso la «varianza explicada» de un eje es $\lambda_k/p$. Con las ciudades, los valores propios son $8{,}4533$; $3{,}2971$; $1{,}2849$; $0{,}5820$; $0{,}2919$; … (suman $15$), los porcentajes $56{,}36$; $21{,}98$; $8{,}57$; $3{,}88$; $1{,}95\,\%$ y los acumulados $56{,}36$; $78{,}34$; $86{,}90$; $90{,}78\,\%$. `scikit-learn` divide entre $n-1$: su `explained_variance_` da $8{,}5966=8{,}4533\cdot60/59$, con los mismos porcentajes. El significado de una componente se lee en su correlación con cada indicador.

**Proposición 4.3** (la correlación de un indicador con un eje). En el ACP normado, la correlación entre el indicador $j$ y la componente $k$ es

$$
\operatorname{corr}(z^j,C_k)=\sqrt{\lambda_k}\;u_{jk}=G_{jk}.\tag{4.3}
$$

**Demostración · [Proposición 4.3](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#mv04-prop-correlacion).** Los dos tienen media 0, de modo que la correlación es la covarianza dividida por las desviaciones. $\operatorname{Var}(z^j)=1$ porque el indicador está reducido y $\operatorname{Var}(C_k)=\lambda_k$ por [(4.2)](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#eq:mv04-var). La covarianza es $\frac1n(z^j)^\top C_k=\frac1n(z^j)^\top Zu_k=\bigl(\tfrac1nZ^\top Zu_k\bigr)_j=(Ru_k)_j=\lambda_ku_{jk}$. Entonces $\operatorname{corr}=\lambda_ku_{jk}/(1\cdot\sqrt{\lambda_k})=\sqrt{\lambda_k}\,u_{jk}$. $\blacksquare$

∎

La tabla de correlaciones de los indicadores con los tres primeros ejes (desarrollo, clima y movilidad, como se verá) cuenta la historia de cada uno.

| indicador | eje 1 | eje 2 | eje 3 |
|---|---|---|---|
| canasta | $0{,}950$ | $0{,}092$ | $0{,}009$ |
| informal | $-0{,}930$ | $0{,}117$ | $-0{,}105$ |
| médicos | $0{,}920$ | $0{,}233$ | $-0{,}008$ |
| ingreso | $0{,}911$ | $0{,}167$ | $0{,}075$ |
| alquiler | $0{,}907$ | $0{,}223$ | $-0{,}039$ |
| desempleo | $-0{,}899$ | $-0{,}054$ | $0{,}022$ |
| temperatura | $-0{,}190$ | $0{,}951$ | $0{,}041$ |
| sol | $-0{,}136$ | $0{,}939$ | $0{,}139$ |
| lluvia | $0{,}249$ | $-0{,}936$ | $-0{,}027$ |
| mortalidad | $-0{,}799$ | $0{,}449$ | $-0{,}068$ |
| ciclovía | $0{,}212$ | $0{,}003$ | $0{,}914$ |
| viaje | $0{,}614$ | $0{,}240$ | $-0{,}619$ |

El eje 1 es el **desarrollo**: canasta, médicos, ingreso, alquiler y esperanza de vida ($0{,}901$) suben juntos; informalidad, desempleo y mortalidad infantil bajan. El eje 2 es el **clima**: temperatura y sol de un lado, lluvia del otro, y la mortalidad asoma ($0{,}449$): las ciudades cálidas y secas del Norte tienen más mortalidad que las frescas del Sur. El eje 3 ($8{,}57\,\%$) es la **movilidad**: ciclovía ($0{,}914$) contra tiempo de viaje ($-0{,}619$).

*Diagrama: **Con o sin reducir.** Los pesos de los 15 indicadores en el primer eje con dos análisis. Sobre covarianzas (sin reducir) la lluvia pesa $0{,}780$ y el sol $-0{,}626$, y el resto casi cero; el eje 1 se lleva el $57{,}20\,\%$. Sobre correlaciones (reducido) ningún peso pasa de $0{,}33$ y el eje 1 es el desarrollo, con $56{,}36\,\%$.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#04-diagrama-10))

**Con o sin reducir.** El ACP se puede hacer sobre las **covarianzas** $S=Y^\top Y/n$ (solo centrada) o sobre las **correlaciones** $R$ (centrada y reducida). Con las unidades originales no se parecen: la lluvia (milímetros al año) tiene varianza $346\,434$, el ingreso $300\,379$ y el sol $233\,289$, mientras la canasta tiene $9\,664$ y el pasaje $0{,}05$. El eje 1 sin reducir guarda el $57{,}20\,\%$ pero es casi la lluvia (peso $0{,}780$) con el sol ($-0{,}626$): el análisis descubrió qué indicador tiene las unidades más grandes, no qué distingue a las ciudades. Con la lluvia en metros, el primer eje pasa a ser el ingreso ($0{,}887$). Reducir hace que el resultado no dependa de las unidades (la correlación no cambia al cambiar de escala, [cap. 3](https://aaramirez.github.io/mate-multivariante/03-invarianza-y-geometrias-de-klein.html)); si los indicadores ya comparten unidades (precios en pesos, notas de 0 a 5), no reducir conserva las diferencias de varianza.

> **Laboratorio interactivo: Con o sin reducir: haz el análisis sobre covarianzas y sobre correlaciones y mira cómo el indicador de mayor escala se adueña del primer eje**
>
> Eliges el análisis (covarianzas o correlaciones), un indicador y un cambio de unidad (de $10^{-3}$ a $10^{3}$, por ejemplo de milímetros a metros). A la izquierda se ven los pesos de los 15 indicadores en el primer eje; a la derecha, el primer plano de las ciudades. Antes de cambiar nada, apuesta qué indicador domina el eje sin reducir y comprueba. ¿Qué le pasa al análisis sobre correlaciones al multiplicar el ingreso por 1 000? ¿Y al análisis sobre covarianzas?
>
> A la izquierda, el peso de cada indicador en el primer eje (el vector propio). A la derecha, el primer plano. Cambia la unidad de un indicador (de milímetros a metros, de pesos a miles de pesos) y mira qué análisis se entera. Casi todos los indicadores se miden en unidades distintas: reducir es la forma de no depender de ellas.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#04-lab-5

## Auxiliares para la interpretación: contribuciones, cosenos cuadrados y el círculo de correlaciones

> **Imagínalo así.** De la sombra de una escultura caben dos preguntas: qué partes la **forman** (las que más se alejan del centro) y qué partes se ven **fielmente** en ella (las casi paralelas a la pared). Una pieza puede aportar mucho a la forma y otra, de canto, dejar una sombra que engaña.

Los dos auxiliares de las ciudades vienen del cap. 2: la **contribución** de la ciudad $i$ al eje $k$, $\mathrm{CTR}_{ik}=F_{ik}^2/(n\lambda_k)$, suma $100\,\%$ sobre las ciudades y dice **cuánto construye** esa ciudad el eje; la **calidad de representación** (*squared cosine*), $\cos^2_{ik}=F_{ik}^2/\|z_i\|^2$, suma 1 sobre los ejes (por Pitágoras, $\|z_i\|^2=\sum_kF_{ik}^2$) y dice **cuánto de la ciudad** cae sobre el eje; en el plano, suma los dos primeros.

*Diagrama: **Contribución y calidad.** A la izquierda, las ocho ciudades que más construyen el eje 1: La Capital ($12{,}52\,\%$), Vista Hermosa ($9{,}78$), Los Cactus ($7{,}45$), Lago Hondo ($7{,}16$), Sauces ($5{,}68$). A la derecha, la calidad en el plano de cuatro ciudades: Dunas $0{,}971$, La Capital $0{,}903$, Ventisca $0{,}810$ y Valle Sereno $0{,}156$.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#04-diagrama-6))

**Con las ciudades.** La Capital sola construye el $12{,}52\,\%$ del eje 1 con $1/60=1{,}67\,\%$ de las ciudades, y cuatro (La Capital, Vista Hermosa, Los Cactus y Lago Hondo) hacen más de un tercio. El eje 3 lo construye en un $25{,}04\,\%$ una sola ciudad, Las Torres, con la mayor ciclovía por habitante ($54{,}8$ km por 100 000, contra $12{,}05$ de media): sin ella, ese eje no tendría esa forma. En calidad, La Capital se ve bien ($0{,}903$) y Valle Sereno no ($0{,}156$): está cerca del promedio (distancia al cuadrado $3{,}06$, contra $15$ de media) y lo poco que se aparta no cae en el plano. La regla: **una proximidad en el plano solo es real entre ciudades bien representadas**.

Para los **indicadores** valen las mismas ideas, con una simplificación: la contribución de la variable $j$ al eje $k$ es $u_{jk}^2$ (suman 1) y la calidad es $G_{jk}^2$. El **círculo de correlaciones** (*correlation circle*) dibuja cada indicador como la flecha $(G_{j1},G_{j2})$. Que las flechas no se salgan del círculo de radio 1 se demuestra con la descomposición espectral.

**Proposición 4.4** (los indicadores caen dentro del círculo unidad). Para cada indicador $j$, $\sum_{k=1}^pG_{jk}^2=1$. En consecuencia $G_{j1}^2+G_{j2}^2\le1$, la flecha del indicador queda dentro del círculo de radio 1 y su longitud al cuadrado es la calidad de $j$ en el plano.

**Demostración · [Proposición 4.4](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#mv04-prop-circulo).** Con $R=U\Lambda U^\top$, la entrada diagonal es $R_{jj}=\sum_k\lambda_ku_{jk}^2=\sum_kG_{jk}^2$. Pero $R_{jj}=1$ (es la varianza del indicador reducido), así que la suma vale 1. Con todos los sumandos no negativos, los dos primeros suman a lo más 1. Geométricamente: $z^j$ tiene norma 1 y los $G_{jk}$ son sus coordenadas respecto de los $v_k$ ortonormales. $\blacksquare$

∎

Una flecha que toca el círculo está **bien representada**: su indicador casi vive en el plano. Una flecha corta está mal representada, y lo que parece verse en ella puede engañar. De la misma identidad, la correlación entre dos indicadores es $r_{jj'}=\sum_kG_{jk}G_{j'k}$ sobre **todos** los ejes, y el plano solo da los dos primeros términos. Con temperatura y lluvia, el plano da $(-0{,}190)(0{,}249)+(0{,}951)(-0{,}936)=-0{,}937$, muy cerca de la correlación verdadera, $-0{,}924$. Con viaje y ciclovía, el plano da $+0{,}131$ y la correlación verdadera es $-0{,}296$: tienen signos distintos, porque ambas son flechas cortas y casi toda su relación vive en el eje 3. De ahí la regla: ángulos agudos, rectos y opuestos significan correlación positiva, nula y negativa **solo si las flechas son largas**.

*Diagrama: **El círculo de correlaciones del plano 1-2.** Temperatura, sol y lluvia (clima) apuntan arriba y abajo, sobre el eje 2; canasta, ingreso, médicos, esperanza, alquiler, público y pasaje, a la derecha, y desempleo, informal y mortalidad, a la izquierda, sobre el eje 1. Ciclovía y viaje son cortas: las arma el eje 3, y en este plano no se pueden leer.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#04-diagrama-4))

> **Laboratorio interactivo: El círculo de correlaciones: activa y desactiva indicadores y mira cómo se reacomodan las flechas**
>
> Quince casillas, una por indicador. Los activos construyen los ejes, que se recalculan en vivo; los apagados no participan, pero se proyectan sobre los ejes nuevos con una flecha punteada. ¿Qué pasa con el eje 2 cuando se apaga el clima? ¿Qué eje pasa a ser el primero con solo el clima activo? ¿Cuánto cambian las flechas del desarrollo al quitar el transporte?
>
> Cada casilla activa o desactiva un indicador. Los activos construyen los ejes y se recalculan; los apagados no participan, pero se proyectan sobre los ejes nuevos (flecha punteada). Prueba: apaga los tres del clima y mira qué pasa con el eje 2.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#04-lab-2

## Selección del número de componentes: el codo, Kaiser y el análisis paralelo

> **Imagínalo así.** De un examen de quince preguntas, las tres primeras dicen casi todo del estudiante y las demás repiten o miden ruido. Para decidir hasta dónde leer hay reglas de distinto rigor: parar donde el interés cae (el codo), cuando una pregunta dice menos que una promedio (Kaiser), o cuando no supera a un examen contestado al azar. La última es la más honesta.

Cuántos ejes conservar no lo decide el cálculo. Hay varias reglas, que no siempre coinciden.

- **El codo** (*scree plot*): se dibujan los valores propios y se conserva hasta donde la curva se dobla. Es subjetivo: las diferencias entre valores consecutivos son $5{,}16;\ 2{,}01;\ 0{,}70;\ 0{,}29$ y el doblez puede verse tras el eje 2 o el 3.
- **Kaiser** (*Kaiser criterion*): se conservan los ejes con $\lambda_k>1$, los que explican más que un indicador estandarizado solo. Da 3 ejes ($1{,}2849>1>0{,}5820$) y tiene mala fama: con muchos indicadores conserva demasiados.
- **El 80 % acumulado**: con las ciudades, 3 ejes llegan a $86{,}90\,\%$ (con 2, $78{,}34\,\%$).
- **La barra rota** (*broken stick*): si $p$ se partiera al azar en $p$ trozos, el $k$-ésimo mayor tendría de media $b_k=\sum_{i=k}^p1/i$, que con $p=15$ da $3{,}318;\ 2{,}318;\ 1{,}818;\dots$: el segundo valor propio ($3{,}297$) la supera y el tercero ($1{,}285$) no: 2 ejes.
- **El análisis paralelo** (*parallel analysis*, de Horn, 1965): se simulan muchas tablas del mismo tamaño ($60\times15$) **sin estructura**, se calculan sus valores propios y se conservan los ejes cuyo valor propio supera el del azar (la media o el percentil 95). Hace falta porque, aunque nada se relacione, una $R$ muestral de 60 observaciones tiene valores propios mayores que 1.

*Diagrama: **El codo y las reglas.** Los ocho primeros valores propios (barras) con la línea de Kaiser en 1, la media y el percentil 95 de los valores propios de 100 tablas al azar y la barra rota. El valor propio 2 pasa todas las reglas; el 3 ($1{,}285$) pasa Kaiser pero queda debajo del azar ($1{,}549$ de media, $1{,}682$ el percentil 95). A la derecha, el veredicto de cada regla.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#04-diagrama-5))

*Diagrama: **El análisis paralelo paso a paso.** Se simulan tablas sin estructura, se calculan sus valores propios, se resumen con la media o el percentil 95 y se comparan con los de las ciudades. A la derecha, los cuatro primeros ejes: solo los dos primeros superan al azar.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#04-diagrama-11))

Con 100 tablas normales de $60\times15$ y la semilla 2026 de NumPy, los valores propios medios del azar son $1{,}960$; $1{,}720$; $1{,}549$; $1{,}387$ y el percentil 95, $2{,}192$; $1{,}892$; $1{,}682$; $1{,}474$ (el laboratorio usa su propio generador y da valores muy parecidos). El tercer valor propio de las ciudades ($1{,}285$) no los supera: el análisis paralelo conserva **2 ejes**. El resumen honesto: **el plano 1-2 es la imagen principal; el eje 3 (movilidad) tiene una lectura clara pero lo construyen pocas ciudades** (Las Torres sola, un cuarto), y conviene tratarlo con cautela. Los programas hacen el análisis paralelo con `psych::fa.parallel` en R y, en Python, con un bucle de pocas líneas como el del laboratorio.

> **Laboratorio interactivo: El análisis paralelo: compara los valores propios de las ciudades con los de cien tablas al azar del mismo tamaño y mira cuántos componentes quedan por encima**
>
> Apuestas primero cuántos componentes valen la pena; después se simulan $B$ tablas de $60\times15$ con la semilla 2026 (normales independientes, o las mismas columnas con cada una barajada por separado, que conserva las distribuciones y rompe las relaciones) y se dibuja el codo de las ciudades junto a la media y el percentil 95 del azar. ¿Cambia la respuesta con $B=20$ o $B=300$? ¿Y al barajar columnas en lugar de simular normales?
>
> Primero apuesta con el deslizador cuántos componentes valen la pena. Después comprueba: se simulan B tablas del mismo tamaño sin ninguna estructura y se comparan sus valores propios con los de las ciudades. Un componente vale si su valor propio queda por encima del que da el azar.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#04-lab-3

## Variables e individuos suplementarios

> **Imagínalo así.** Llega un concursante tardío: no se reúne de nuevo a los jueces ni se reescriben las reglas; se le aplica el criterio ya fijado y se mira dónde queda.

Un **individuo suplementario** (*supplementary individual*) es una fila que no participa en el cálculo de los ejes pero se proyecta sobre ellos: una ciudad nueva, una ciudad de otro año, el promedio de una región. Se estandariza con la media y la desviación de las **60 activas** y se multiplica por los ejes ya calculados:

$$
F_k(z)=\sum_{j=1}^pz_j\,u_{jk},\qquad z_j=\frac{x_j-\bar x_j}{s_j},\tag{4.4}
$$

sin recalcular nada: no cambia los valores propios ni las contribuciones de nadie. Su calidad es $\cos^2=\sum_{k\le2}F_k(z)^2/\|z\|^2$.

*Diagrama: **Una ciudad suplementaria.** Cuatro pasos para ubicar a Nueva Esperanza: sus 15 indicadores, la estandarización con las medias y desviaciones de las 60 activas, la proyección sobre los ejes ya calculados y la lectura de la posición. Cae en $(2{,}558;\ 0{,}652)$, cerca de Tres Ríos, con calidad $0{,}882$ en el plano.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#04-diagrama-8))

**Con Nueva Esperanza.** Una ciudad fuera de la tabla, con 21,0 °C, $1\,000$ mm de lluvia, un alquiler de $800$ pesos y un ingreso de $2\,300$, queda estandarizada en $z=(0{,}18;\ -0{,}29;\ 0{,}31;\ \dots)$ y se proyecta en $F=(2{,}558;\ 0{,}652)$, con $\cos^2=0{,}882$ en el plano y $0{,}925$ en los tres ejes: su vecina más próxima es Tres Ríos, a $0{,}27$. Si se **recalcularan** los ejes con las 61 ciudades, los valores propios serían $8{,}4699;\ 3{,}2954;\ 1{,}2793$, el plano nuevo formaría con el viejo ángulos de $0{,}10^\circ$ y $0{,}34^\circ$, y la ciudad caería en $(2{,}527;\ 0{,}638)$. Para una ciudad de 60 no hay diferencia práctica; con un caso extremo sí, como muestra el laboratorio.

> **Laboratorio interactivo: Una ciudad suplementaria: agrégala sin recalcular los ejes y mira dónde cae en el plano principal**
>
> Abres los 15 indicadores de una ciudad nueva (empieza en Nueva Esperanza) y cambias los que quieras. Antes de revelar su posición, tocas en el plano dónde crees que caerá; después se muestra, con su calidad $\cos^2$ y sus ciudades vecinas. Con la casilla marcada, los ejes se recalculan con 61 ciudades y se miden los ángulos principales entre el plano viejo y el nuevo. ¿Dónde cae una ciudad «promedio»? ¿Qué pasa con una ciudad extrema al incluirla en el cálculo?
>
> Primero toca el plano donde crees que caerá la ciudad (una cruz marca tu apuesta) y pulsa «Revelar». Después cambia indicadores y mira cómo se mueve. Con la casilla marcada, los ejes se recalculan con 61 ciudades: los círculos huecos son las posiciones de antes.
>
> Se usa en la página: https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#04-lab-4

Una **variable suplementaria cuantitativa** (*supplementary variable*) es una columna que no se usó para los ejes: se estandariza, se calcula su correlación con cada componente y se dibuja como una flecha punteada dentro del círculo. La **población** tiene correlación $0{,}643$ con el eje 1 (las ciudades grandes tienden a ser más desarrolladas) y $0{,}279$ con el 2; tener metro (0 o 1), $0{,}466$ con el eje 1; y la coordenada $y$ del mapa, $-0{,}299$ y $0{,}880$: la geografía aparece sin habérsela dado al análisis, la mejor prueba de que el eje 2 es de verdad norte-sur. La coordenada $x$, en cambio, no se relaciona con ninguno ($0{,}055$; $-0{,}086$; $0{,}025$).

## Variables cualitativas suplementarias y los valores test

> **Imagínalo así.** Si 20 de 60 personas son de un barrio y su estatura promedio es algo mayor que la general, puede ser casualidad: veinte personas al azar también se apartan un poco. La pregunta es **cuántas veces** supera lo que se aparta lo que el azar suele apartarse. Ese conteo, en desviaciones típicas, es el valor test.

Una **variable cualitativa suplementaria** (la región, tener metro, ser capital regional) no entra en el ACP, pero cada **modalidad** (*category*) define un grupo de ciudades y se ubica en el **centro de gravedad** de sus ciudades (las cruces de la figura de la sección 2). Falta saber si la modalidad está **de verdad** apartada del origen en un eje o es el tipo de aparte que produce el azar. Para eso sirve el **valor test** (*test value*, `v.test` en FactoMineR).

Si la modalidad tiene $n_c$ ciudades, su coordenada en el eje $k$ es el promedio $\bar F_{k}^{(c)}$ de sus $F_{ik}$. Sin relación con el eje, esas $n_c$ ciudades serían una muestra al azar **sin reposición** de las $n=60$, cuyas coordenadas tienen media 0 y varianza $\lambda_k$ (por [(4.2)](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#eq:mv04-var)). Su promedio tiene media 0 y varianza $\frac{n-n_c}{n-1}\cdot\frac{\lambda_k}{n_c}$ (ejercicio 7) y, para $n_c$ no muy pequeño, es aproximadamente normal. El valor test es el promedio dividido entre esa desviación:

$$
v_k^{(c)}=\frac{\bar F_k^{(c)}}{\sqrt{\dfrac{n-n_c}{n-1}\cdot\dfrac{\lambda_k}{n_c}}}.\tag{4.5}
$$

Bajo la hipótesis nula $v$ es aproximadamente $N(0,1)$ (hipergeométrica y aproximación normal), y $|v|>1{,}96$ marca una modalidad apartada al $5\,\%$. Verificación por simulación, para el Sur y el eje 2: la desviación del promedio de 20 000 muestras de 20 ciudades es $0{,}3360$ y la fórmula da $0{,}3343$.

*Diagrama: **El valor test.** La campana es la distribución del promedio de 20 ciudades al azar en el eje 2, medida en desviaciones. El promedio real de las 20 ciudades del Sur, $-2{,}056$, queda a $-6{,}15$ desviaciones; el del Norte, a $5{,}14$, y el del Centro, a $1{,}01$, dentro de lo normal. A la derecha, la tabla de valores test de las regiones y del metro en los ejes 1 y 2.* ([ver el diagrama](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#04-diagrama-9))

**Con las ciudades.** En el eje 2 (clima), el Norte tiene valor test $5{,}14$ y el Sur $-6{,}15$: la región se separa claramente en el clima. En el eje 1, el Norte ($-3{,}23$) y el Centro ($2{,}23$) se apartan y el Sur ($0{,}99$) no. Las 9 ciudades **con metro** están lejos en el eje 1 ($3{,}58$) y en el eje 2 ($1{,}90$) no llegan a $1{,}96$; las tres capitales regionales dan $2{,}31$ en el eje 1. Dos advertencias: con muchas modalidades y varios ejes se hacen muchas pruebas a la vez y alguna saldrá significativa por azar (conviene mirar los valores muy grandes, no los que rozan 1,96); y el valor test supone modalidades (*categories*) que no se eligieron mirando los ejes.

### Práctica (en la terminal): Corre el ACP con `sklearn.decomposition.PCA` sobre datos estandarizados y con `FactoMineR::PCA` en R, y compara los valores propios, las coordenadas y las cifras de la ciudad suplementaria

Vas a repetir en Python y en R el análisis del capítulo: valores propios, correlaciones, la contribución de La Capital, Nueva Esperanza como suplementaria y, en R, los valores test de la región. La carpeta `multivariante` la crea el [cap. 1](https://aaramirez.github.io/mate-multivariante/01-tablas-y-distancias.html); si llegaste directo, créala así y baja los datos:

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

1. En Python. Guarda este programa como `acp.py` en la carpeta.

```
"""ACP de las 60 ciudades con scikit-learn: valores propios, plano principal, círculo de correlaciones y una ciudad suplementaria.
Uso: python acp.py   (en la carpeta multivariante, con el entorno activado; escribe acp.png)"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

from ciudades import ciudades, indicadores

df = ciudades()
I = indicadores()
n = len(df)
esc = StandardScaler()                      # centra y reduce con 1/n, la convención del curso
Z = esc.fit_transform(df[I])
pca = PCA().fit(Z)

lam = pca.explained_variance_ * (n - 1) / n   # sklearn divide entre n - 1; el curso, entre n
print("valores propios (curso):    ", np.round(lam[:4], 4))
print("explained_variance_ (n - 1):", np.round(pca.explained_variance_[:4], 4))
print("inercia %:", np.round(100 * pca.explained_variance_ratio_[:4], 2), " acumulado plano 1-2:", round(100 * pca.explained_variance_ratio_[:2].sum(), 2))

F = pca.transform(Z)                          # coordenadas de las ciudades
G = pca.components_.T * np.sqrt(lam)          # correlaciones de los indicadores con los ejes
print("\nlas 5 correlaciones mayores con el eje 1:")
for j in np.argsort(-np.abs(G[:, 0]))[:5]:
    print(f"  {I[j]:12s} {G[j, 0]:7.3f}")
i = df.index[df.ciudad == "La Capital"][0]
print("\nLa Capital: coordenadas", np.round(F[i, :2], 3), " contribución al eje 1: %.2f %%" % (100 * F[i, 0] ** 2 / (n * lam[0])), " cos2 plano: %.3f" % ((F[i, :2] ** 2).sum() / (Z[i] ** 2).sum()))

# ciudad suplementaria: se estandariza con la media y la desviación de las 60 y se proyecta, sin recalcular nada
nueva = pd.DataFrame([[21.0, 1000, 2500, 800, 660, 1.10, 78.0, 3.60, 8.0, 31.0, 20.0, 40.0, 6.5, 2300, 28.0]], columns=I)
fn = pca.transform(esc.transform(nueva))[0]
print("\nNueva Esperanza (suplementaria): plano", np.round(fn[:2], 3))

fig, ejes = plt.subplots(1, 2, figsize=(12, 5.5))
colores = {"Norte": "tab:red", "Centro": "tab:blue", "Sur": "tab:green"}
ax = ejes[0]
ax.scatter(F[:, 0], F[:, 1], c=df.region.map(colores), s=28)
ax.scatter(*fn[:2], c="k", s=90, marker="*")
ax.annotate("Nueva Esperanza", fn[:2], textcoords="offset points", xytext=(6, 6))
ax.annotate("La Capital", F[i, :2], textcoords="offset points", xytext=(-60, 6))
ax.axhline(0, c="gray", lw=0.7)
ax.axvline(0, c="gray", lw=0.7)
ax.set_xlabel(f"Eje 1 ({100 * pca.explained_variance_ratio_[0]:.1f} %)")
ax.set_ylabel(f"Eje 2 ({100 * pca.explained_variance_ratio_[1]:.1f} %)")
ax = ejes[1]
ax.add_patch(plt.Circle((0, 0), 1, fill=False, color="gray"))
for j, nombre in enumerate(I):
    ax.arrow(0, 0, G[j, 0], G[j, 1], head_width=0.02, color="tab:blue", length_includes_head=True)
    ax.annotate(nombre, (G[j, 0], G[j, 1]), fontsize=8)
ax.set_xlim(-1.15, 1.15)
ax.set_ylim(-1.15, 1.15)
ax.set_aspect("equal")
ax.set_xlabel("Eje 1")
ax.set_ylabel("Eje 2")
plt.tight_layout()
plt.savefig("acp.png", dpi=120)
plt.show()
```

```
python acp.py
```

2. En R. Guarda este guion como `acp.R` (en R instalado: `install.packages("FactoMineR")` una vez) y córrelo, o pégalo en [webR](https://webr.r-wasm.org/latest/), el R del navegador, donde `FactoMineR` está disponible.

```
# ACP de las 60 ciudades con FactoMineR: valores propios, correlaciones, contribuciones, ciudad y variable cualitativa suplementarias
library(FactoMineR)
d <- read.csv("https://aaramirez.github.io/mate-multivariante/datos/ciudades.csv", fileEncoding = "UTF-8")
ind <- c("temperatura", "lluvia", "sol", "alquiler", "canasta", "pasaje", "esperanza", "medicos", "mortalidad",
         "viaje", "ciclovia", "publico", "desempleo", "ingreso", "informal")
nueva <- c(21.0, 1000, 2500, 800, 660, 1.10, 78.0, 3.60, 8.0, 31.0, 20.0, 40.0, 6.5, 2300, 28.0)
x <- d[, ind]
rownames(x) <- d$ciudad
x61 <- rbind(x, "Nueva Esperanza" = nueva)
x61$region <- c(d$region, "Centro")          # la columna cualitativa suplementaria (la región de la ciudad nueva no se usa)
res <- PCA(x61, scale.unit = TRUE, ncp = 5, ind.sup = 61, quali.sup = 16, graph = FALSE)
print(round(res$eig[1:4, ], 3))
cat("\nCorrelaciones con el eje 1 (las 5 mayores):\n")
print(round(sort(res$var$coord[, 1], decreasing = TRUE)[1:5], 3))
cat("\nLa Capital: coordenadas", round(res$ind$coord["La Capital", 1:2], 3), " contribución al eje 1:", round(res$ind$contrib["La Capital", 1], 2), "%\n")
cat("Nueva Esperanza (suplementaria):", round(res$ind.sup$coord[1, 1:2], 3), "\n")
cat("\nValores test de la región (ejes 1 y 2):\n")
print(round(res$quali.sup$v.test[, 1:2], 2))
```

```
Rscript acp.R
```

**Qué observar:** que los valores propios coinciden: $8{,}453$; $3{,}297$; $1{,}285$; $0{,}582$, con $56{,}36$ y $21{,}98\,\%$ de inercia; que `scikit-learn` imprime además $8{,}5966=8{,}4533\cdot60/59$ por dividir entre $n-1$, sin cambiar los porcentajes; que La Capital cae en $(7{,}968;\ 2{,}078)$ con $12{,}52\,\%$ del eje 1 y Nueva Esperanza, suplementaria, en $(2{,}558;\ 0{,}652)$, en los dos; y que los valores test de R para la región (Norte $-3{,}23$ y $5{,}14$; Centro $2{,}23$ y $1{,}01$; Sur $0{,}99$ y $-6{,}15$) son los de la figura de la sección anterior. El **signo de un eje** puede salir invertido de una herramienta a otra: $u_k$ y $-u_k$ generan la misma recta y las interpretaciones no cambian.

> **En la práctica.** **Dónde vive el ACP.** `PCA` de `scikit-learn` calcula la SVD de $Z$ (sin formar $R$, por estabilidad); en R, `prcomp` hace lo mismo y `FactoMineR::PCA` añade las ayudas de este capítulo (contribuciones, $\cos^2$, suplementarios, `v.test`), que `factoextra` dibuja. Se usa para comprimir imágenes y reducir la dimensión antes de otro modelo (los *eigenfaces* de reconocimiento de caras son los ejes del ACP de fotos de rostros); en finanzas, tres componentes de la curva de tipos de interés (nivel, pendiente, curvatura) explican casi toda su variación; en genética de poblaciones, los dos primeros ejes del genoma reproducen el mapa geográfico; y en los **índices de calidad de vida** y de desarrollo una sola componente combina los indicadores, como el eje 1 de este capítulo. Dos precauciones: reducir si las unidades difieren y mirar la calidad antes de interpretar una cercanía.

## Ejercicios

**Ejercicio 4.1** ★☆☆. Dos indicadores estandarizados tienen correlación $r=0{,}60$. Halla los valores propios de su matriz de correlaciones, los ejes y el porcentaje de la inercia que guarda el eje 1. ¿Y si $r=-0{,}60$?

**Pista.** El polinomio característico de $\begin{pmatrix}1&r\\r&1\end{pmatrix}$ es $(1-\lambda)^2-r^2$. Para los ejes, resuelve $(R-\lambda I)u=0$.

**Solución.** Los valores propios son $1\pm r=1{,}6$ y $0{,}4$, con ejes $(1,1)/\sqrt2$ y $(1,-1)/\sqrt2$. El eje 1 guarda $1{,}6/2=80\,\%$. Con $r=-0{,}60$ los valores propios son los mismos ($1+|r|$ y $1-|r|$), pero ahora el eje 1 es $(1,-1)/\sqrt2$, la diagonal descendente: los indicadores van en sentido contrario y el «tamaño» es la diferencia.

**Ejercicio 4.2** ★☆☆. La canasta tiene correlaciones $0{,}950$ con el eje 1 y $0{,}092$ con el eje 2. Calcula su calidad de representación en el plano 1-2 y su contribución al eje 1 si $\lambda_1=8{,}4533$. ¿Se puede leer su relación con otros indicadores en el círculo?

**Pista.** La calidad es la suma de los cuadrados de las correlaciones con los ejes del plano; la contribución de la variable es $G_{j1}^2/\lambda_1$.

**Solución.** La calidad es $0{,}950^2+0{,}092^2=0{,}9025+0{,}0085=0{,}911$ (la longitud de su flecha es $0{,}954$). La contribución es $0{,}9025/8{,}4533=10{,}7\,\%$. Sí: la flecha es larga y casi toca el círculo.

**Ejercicio 4.3** ★★☆. Demuestra que las contribuciones de las variables a un eje suman 1, donde la contribución de $j$ al eje $k$ es $G_{jk}^2/\lambda_k$, y que es igual a $u_{jk}^2$. Con $u_1$ de norma 1, ¿qué indicador tiene la mayor contribución al eje 1 de las ciudades?

**Pista.** Usa $G_{jk}=\sqrt{\lambda_k}u_{jk}$ y que $u_k$ tiene norma 1.

**Solución.** $G_{jk}^2/\lambda_k=\lambda_ku_{jk}^2/\lambda_k=u_{jk}^2$, y $\sum_ju_{jk}^2=\|u_k\|^2=1$. La mayor del eje 1 es la canasta, con $u_{j1}^2=10{,}67\,\%$ (siguen informal, $10{,}22$, y médicos, $10{,}01$): el eje 1 reparte su peso entre ocho o nueve indicadores: es un «índice» y no el reflejo de uno solo.

**Ejercicio 4.4** ★★☆. Valle Sereno tiene coordenadas $(-0{,}526;\ 0{,}448;\ -0{,}260)$ en los tres primeros ejes y $\|z\|^2=3{,}063$. Calcula su $\cos^2$ en el plano 1-2 y en los tres ejes. ¿Qué se puede afirmar de Valle Sereno a partir de su posición en el plano y qué no?

**Pista.** $\cos^2=\sum F_k^2/\|z\|^2$. Compara $\|z\|^2$ con su valor medio, que es 15.

**Solución.** En el plano, $(0{,}2767+0{,}2007)/3{,}063=0{,}156$; en los tres ejes, $(0{,}4774+0{,}0676)/3{,}063=0{,}178$. Es una ciudad cercana al promedio ($\|z\|^2=3{,}06$ contra $15$ de media) y el plano lo muestra: cae casi en el origen. Pero con $\cos^2=0{,}156$, **en qué dirección** cae y **quién** queda a su lado no se puede interpretar: lo poco que se aparta del promedio está casi todo fuera del plano.

**Ejercicio 4.5** ★★☆. Una ciudad suplementaria tiene $\|z\|^2=7{,}898$ y coordenadas $(2{,}558;\ 0{,}652;\ 0{,}582)$. Halla su calidad en el plano y en tres ejes. Si todos sus indicadores valieran exactamente el promedio de las 60 ciudades, ¿dónde caería y qué pasaría con su calidad?

**Pista.** Con todos los $z_j=0$, la fórmula de proyección da cero.

**Solución.** En el plano $(6{,}544+0{,}425)/7{,}898=0{,}882$ y en tres ejes, $(6{,}544+0{,}425+0{,}339)/7{,}898=0{,}925$. Una ciudad exactamente promedio tiene $z=0$ y cae en el origen, con $\|z\|^2=0$: el cociente $\cos^2$ es $0/0$ y no está definido.

**Ejercicio 4.6** ★★★. Sea $D=\operatorname{diag}(d_1,\dots,d_p)$ con $d_j>0$ y $X'=XD$ la tabla con las columnas en otras unidades. Demuestra que (a) la matriz de correlaciones de $X'$ es la de $X$ y por tanto el ACP normado no cambia; (b) la matriz de covarianzas es $S'=DSD$ y sus vectores propios **no** son, en general, $D^{-1}$ por los de $S$. Usa (b) para explicar por qué la lluvia domina el ACP sin reducir.

**Pista.** En (a) escribe $Z'$ en función de $Z$. En (b) calcula $S'(D^{-1}u)$ y mira si es múltiplo de $D^{-1}u$ para $u$ vector propio de $S$.

**Solución.** (a) Las columnas de $X'$ tienen media $d_j\bar x_j$ y desviación $d_js_j$, así que $Z'_{ij}=(d_jx_{ij}-d_j\bar x_j)/(d_js_j)=Z_{ij}$ y $R'=R$. (b) $S'=DSD$. Si $Su=\lambda u$, entonces $S'(D^{-1}u)=DSu=\lambda Du$, que no es múltiplo de $D^{-1}u$ salvo que $D^2$ sea múltiplo de la identidad: multiplicar por escalas distintas **no es** una rotación y los ejes cambian. En milímetros la varianza de la lluvia es $346\,434$, mucho mayor que las demás, y el eje de mayor varianza se orienta hacia ella; en metros, $d=10^{-3}$ la deja en $0{,}35$ y el primer eje es otro.

**Ejercicio 4.7** ★★★. Demuestra que si se eligen $m$ elementos al azar sin reposición de una lista de $n$ números $a_1,\dots,a_n$ de media 0 y varianza $\sigma^2=\frac1n\sum a_i^2$, su promedio tiene varianza $\dfrac{n-m}{n-1}\dfrac{\sigma^2}{m}$. Con ello justifica el denominador del valor test de [(4.5)](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#eq:mv04-vtest).

**Pista.** Con indicadores $I_i$ de que el elemento $i$ está en la muestra, el promedio es $\frac1m\sum_iI_ia_i$. Calcula $E(I_i)$, $\operatorname{Var}(I_i)$ y $\operatorname{Cov}(I_i,I_{i'})$ y usa $\sum a_i=0$.

**Solución.** $E(I_i)=m/n$, $\operatorname{Var}(I_i)=\frac mn(1-\frac mn)$ y, para $i\ne i'$, $\operatorname{Cov}(I_i,I_{i'})=-\frac{m(n-m)}{n^2(n-1)}$. Como $\sum_{i\ne i'}a_ia_{i'}=(\sum a_i)^2-\sum a_i^2=-n\sigma^2$, $\operatorname{Var}(\sum I_ia_i)=\frac{m(n-m)}{n^2}n\sigma^2+\frac{m(n-m)}{n^2(n-1)}n\sigma^2=\frac{m(n-m)}{n-1}\sigma^2$. Al dividir entre $m^2$ queda $\frac{n-m}{n-1}\frac{\sigma^2}m$. Con $a_i=F_{ik}$ y $\sigma^2=\lambda_k$ es el denominador de [(4.5)](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html#eq:mv04-vtest). (El factor $\frac{n-m}{n-1}$ vale 0 si $m=n$: el promedio de todos es 0.)

## Con la IA

### Prompt para la IA: Interpreta mi ACP

```
Te paso las coordenadas de mis individuos, las correlaciones de mis variables con los dos primeros ejes, los valores propios y si centré y reduje. Dime, en orden: si tiene sentido no reducir con esas unidades; cuántos ejes conservarías con el codo, Kaiser y el análisis paralelo y por qué discrepan; qué nombre le pondrías a cada eje con las correlaciones mayores de 0,7; qué individuos construyen cada eje y cuáles se ven mal en el plano (calidad menor de 0,5); y qué variable extra proyectarías como suplementaria para comprobar mi lectura.
```

## La idea clave

El ACP busca la dirección de mayor inercia proyectada y después la mejor perpendicular, y así sucesivamente: Pearson lo ve como la recta más cercana y Hotelling como la variable de mayor varianza, y por Pitágoras es lo mismo. Los ejes son los vectores propios de $R$; la varianza de la componente $k$ es $\lambda_k$ y suman $p$; la correlación del indicador $j$ con el eje $k$ es $\sqrt{\lambda_k}u_{jk}$, y por eso las flechas del círculo no salen de él. Con las ciudades, el plano 1-2 guarda el $78{,}34\,\%$: desarrollo y clima. El número de ejes lo decide un criterio contra el azar (análisis paralelo: 2; Kaiser: 3); lo mal representado no se interpreta (Valle Sereno, $\cos^2=0{,}156$); y lo que no participó se proyecta sin recalcular (Nueva Esperanza) y se juzga con el valor test (Sur: $-6{,}15$ en el eje 2).

*Las componentes principales son los ejes de inercia máxima de la nube, y sus valores propios dicen cuánta inercia guarda cada uno.*

## Pruébate

### Pruébate

- **¿Por qué minimizar la distancia de los puntos al eje es lo mismo que maximizar la varianza proyectada?**
  Respuesta: Porque la inercia total es fija y se parte, por Pitágoras, en la parte proyectada sobre el eje y la que queda afuera: lo que sube una baja la otra.
- **¿Cuánto suman los valores propios del ACP normado y por qué?**
  Respuesta: Suman $p=15$, la traza de $R$, porque cada indicador reducido tiene varianza 1.
- **¿Por qué las flechas del círculo de correlaciones no se salen del círculo?**
  Respuesta: Porque $\sum_kG_{jk}^2=R_{jj}=1$ sobre todos los ejes, y en el plano solo se suman dos sumandos no negativos.
- **¿Cuándo se puede leer la correlación entre dos indicadores por el ángulo de sus flechas?**
  Respuesta: Cuando las dos flechas son largas, es decir, están bien representadas en el plano; si una es corta, el plano puede dar hasta el signo contrario (viaje y ciclovía).
- **¿Por qué el análisis paralelo conserva 2 ejes si Kaiser conserva 3?**
  Respuesta: Porque $\lambda_3=1{,}285$ supera 1 pero no supera lo que da una tabla de puro ruido del mismo tamaño ($1{,}549$ de media).

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es un *biplot* y en qué se diferencia del plano de ciudades más el círculo de correlaciones dibujados por separado?
   Pista: busca «biplot Gabriel 1971 PCA».
2. ¿Cómo se hace un ACP cuando faltan datos en la tabla?
   Pista: busca «missMDA imputePCA regularized iterative PCA».
3. ¿Qué es el ACP con núcleo (*kernel PCA*) y qué problema resuelve que el ACP lineal no?
   Pista: busca «kernel PCA Schölkopf scikit-learn».
4. ¿Cuándo es mejor el análisis de correspondencias o el de correspondencias múltiples (ACM, *multiple correspondence analysis*) que el ACP?
   Pista: lee los caps. 7 y 8 de este curso y busca «correspondence analysis versus PCA categorical».

## Para saber más

### Para saber más

- [Principal component analysis](https://en.wikipedia.org/wiki/Principal_component_analysis) · definición, historia y variantes del ACP, en inglés
- [Scree plot](https://en.wikipedia.org/wiki/Scree_plot) · el codo y las reglas para elegir el número de componentes, en inglés
- [sklearn.decomposition.PCA](https://scikit-learn.org/stable/modules/generated/sklearn.decomposition.PCA.html) · la clase de la práctica, con la nota sobre el divisor n-1
- [FactoMineR](https://cran.r-project.org/package=FactoMineR) · el paquete de R de Husson, Lê y Pagès con PCA, suplementarios y v.test
- [psych](https://cran.r-project.org/package=psych) · el paquete de R con fa.parallel, el análisis paralelo de Horn
- [Karl Pearson](https://en.wikipedia.org/wiki/Karl_Pearson) · su vida y el artículo de 1901 sobre las rectas y planos de mejor ajuste, en inglés
- [Harold Hotelling](https://en.wikipedia.org/wiki/Harold_Hotelling) · su vida y el artículo de 1933 sobre las componentes principales, en inglés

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
