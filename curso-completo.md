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
- Dispersión multidimensional: el mejor k-plano en Rⁿ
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
- Haz rara una modalidad y mira cómo domina el primer eje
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
