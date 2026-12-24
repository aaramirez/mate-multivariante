"""Los datos del curso «Análisis multivariante»: sesenta ciudades ficticias de un país inventado.

Guarda este archivo como ciudades.py en tu carpeta `multivariante` y úsalo así:

    from ciudades import ciudades, indicadores, transporte, encuesta, carreteras
    df = ciudades()          # 60 filas: ciudad, región, x, y (km), población (miles), 15 indicadores y 3 binarias
    X = df[indicadores()]    # la tabla de 60 x 15

Todo es ficticio. Los laboratorios del curso usan exactamente estas mismas cifras.
"""
from io import StringIO

import pandas as pd

INDICADORES = [["temperatura", "Temperatura media", "°C", "clima"], ["lluvia", "Lluvia", "mm al año", "clima"], ["sol", "Horas de sol", "horas al año", "clima"], ["alquiler", "Alquiler", "pesos al mes", "costo"], ["canasta", "Canasta básica", "pesos al mes", "costo"], ["pasaje", "Pasaje de bus", "pesos por viaje", "costo"], ["esperanza", "Esperanza de vida", "años", "salud"], ["medicos", "Médicos", "por 1 000 habitantes", "salud"], ["mortalidad", "Mortalidad infantil", "por 1 000 nacidos vivos", "salud"], ["viaje", "Tiempo de viaje al trabajo", "minutos", "transporte"], ["ciclovia", "Ciclovías", "km por 100 000 habitantes", "transporte"], ["publico", "Viajes en transporte público", "%", "transporte"], ["desempleo", "Desempleo", "%", "empleo"], ["ingreso", "Ingreso medio", "pesos al mes", "empleo"], ["informal", "Empleo informal", "% del empleo", "empleo"]]
MEDIOS = [["a_pie", "A pie"], ["bicicleta", "Bicicleta"], ["bus", "Bus"], ["metro", "Metro"], ["auto", "Auto"], ["moto", "Moto"]]

_CIUDADES = """\
ciudad,region,x,y,poblacion,temperatura,lluvia,sol,alquiler,canasta,pasaje,esperanza,medicos,mortalidad,viaje,ciclovia,publico,desempleo,ingreso,informal,metro,puerto,capital_regional
Arenal,Norte,508,1073,285,27.1,830,2851,490,530,1.08,74.4,2.32,20.3,31.4,7.0,28.1,9.3,1240,48.8,0,0,0
Bahía Seca,Norte,154,1032,133,23.3,712,2551,340,510,0.85,73.4,1.76,15.0,18.3,30.7,31.1,12.1,1410,43.7,0,1,0
Cardonal,Norte,528,1035,63,22.0,672,2903,330,510,0.59,71.9,1.89,21.4,23.3,6.8,15.3,12.9,1330,55.1,0,0,0
Dunas,Norte,213,1060,235,31.6,90,3133,330,500,0.89,70.5,1.49,23.0,25.9,5.4,21.6,12.5,970,52.4,0,0,0
El Salitre,Norte,60,964,388,25.5,511,2844,480,580,0.97,74.0,2.07,21.4,35.1,2.9,24.4,10.1,1350,51.1,0,0,0
Huerta Vieja,Norte,286,942,151,26.3,472,2861,350,540,0.76,73.3,1.61,19.0,22.9,5.0,21.9,12.9,1230,47.2,0,0,0
Los Cactus,Norte,127,1129,50,26.5,282,3031,240,410,0.65,71.5,1.43,31.3,25.0,4.2,4.0,14.1,980,57.1,0,0,0
Mirasol,Norte,324,999,442,26.1,750,3003,850,750,1.12,76.9,4.61,10.4,32.9,18.1,42.8,6.9,2360,26.6,0,0,0
Palmar,Norte,234,930,187,28.9,251,2883,770,710,1.21,76.7,4.28,11.5,29.8,13.8,34.9,7.8,2260,32.0,0,1,0
Piedra Blanca,Norte,46,929,700,26.7,572,3022,610,650,0.88,74.9,2.49,12.9,30.8,9.5,40.4,9.6,1570,41.2,1,0,0
Puerto Alba,Norte,553,1000,1120,22.9,1186,2574,890,700,1.13,78.5,3.29,9.8,35.7,10.3,55.9,8.1,2130,25.8,1,1,1
Punta Coral,Norte,202,974,53,28.7,545,2843,430,530,0.63,72.6,2.17,18.2,19.9,13.2,26.2,10.5,1310,44.4,0,1,0
Río Seco,Norte,238,821,588,23.8,1008,2355,520,610,1.13,75.9,3.06,10.4,30.6,23.4,39.3,10.0,1550,41.1,0,0,0
Sabanal,Norte,405,1058,346,24.5,630,2525,420,510,0.86,72.3,1.71,14.9,25.6,7.3,22.7,11.1,1220,49.7,0,0,0
San Lucero,Norte,529,1157,132,24.1,334,2767,390,510,0.74,72.7,1.85,17.3,13.7,37.4,29.5,13.3,1390,48.9,0,0,0
Solana,Norte,434,998,795,29.6,221,3304,900,730,1.3,76.9,4.5,10.8,37.2,8.5,44.0,6.7,2040,37.4,1,0,0
Tierra Roja,Norte,542,1088,378,26.7,90,2743,450,600,1.34,74.5,2.8,14.8,33.7,6.1,38.0,10.6,1420,34.9,0,0,0
Valle Ocre,Norte,217,832,180,24.8,682,2440,410,530,0.79,73.1,2.0,15.1,27.5,3.6,19.8,9.7,1430,46.2,0,0,0
Villa Brisa,Norte,547,1082,109,26.8,868,2655,280,450,0.73,70.9,1.43,20.4,16.2,12.8,10.4,12.3,1070,60.5,0,0,0
Yaguar,Norte,429,1001,15,26.2,929,2834,360,500,0.71,75.7,2.02,13.2,18.3,13.0,9.4,10.2,1460,41.7,0,0,0
Altamira,Centro,319,559,87,22.8,1130,2705,420,570,0.99,75.5,2.37,10.7,18.6,14.4,18.1,10.1,1650,40.8,1,0,0
Bellavista,Centro,67,697,126,23.8,808,2673,480,610,0.95,76.5,3.38,8.7,31.9,9.9,32.3,10.4,2220,35.2,0,0,0
Campo Real,Centro,46,745,72,21.4,819,2402,400,570,0.99,75.2,2.05,12.4,25.2,6.1,26.2,9.2,1560,39.3,0,0,0
Cerro Azul,Centro,368,595,157,19.6,1429,2116,520,630,0.73,76.8,2.95,9.9,31.2,6.7,23.4,8.3,1960,36.9,0,0,0
Cruz Alta,Centro,47,670,85,21.4,1365,2230,350,520,0.8,73.9,2.04,14.6,23.7,3.9,12.5,10.4,1250,47.1,0,0,0
El Mirador,Centro,396,515,248,20.1,1110,2470,560,650,1.06,77.6,3.62,10.6,24.2,14.2,37.0,8.3,2150,26.6,0,0,0
La Capital,Centro,186,588,2850,20.2,1064,2368,1840,850,1.68,79.3,5.99,5.9,41.3,18.7,71.7,5.4,3230,21.8,1,0,1
Las Torres,Centro,348,754,138,20.3,1312,2545,520,620,0.76,76.8,2.44,12.9,18.7,54.8,40.4,9.8,1730,36.7,0,1,0
Los Robles,Centro,461,768,816,25.5,925,2356,900,750,1.15,77.5,4.88,7.0,34.1,15.7,47.4,7.4,2470,27.2,1,0,0
Monte Claro,Centro,479,745,310,17.6,1197,2554,900,730,1.47,80.0,4.3,6.8,30.7,6.8,37.7,6.5,2700,22.7,0,0,0
Nueva Aurora,Centro,502,717,317,20.1,1032,2428,640,720,1.13,77.8,2.99,9.4,28.0,10.0,39.1,7.2,1950,30.7,0,0,0
Pinares,Centro,431,513,156,13.1,1337,2006,420,520,0.78,75.5,1.77,11.4,22.8,11.0,30.9,9.3,1340,40.4,0,0,0
Puente Viejo,Centro,396,564,274,17.2,1318,1924,570,630,0.89,75.7,2.25,11.7,28.8,12.9,36.1,8.7,1330,44.4,0,0,0
Rinconada,Centro,354,641,284,22.2,702,2665,640,590,0.98,77.6,2.8,8.4,28.8,17.1,40.1,6.9,2120,32.4,0,0,0
San Andrés del Valle,Centro,220,622,32,21.4,1004,2683,540,600,0.96,75.9,3.62,7.8,12.5,30.6,29.8,7.8,1800,36.3,0,0,0
Santa Inés,Centro,87,473,86,17.6,1160,2441,650,760,1.08,77.5,3.46,7.8,22.2,10.9,29.3,5.9,2450,27.7,0,0,0
Tres Ríos,Centro,46,474,940,22.2,1342,2475,950,730,1.16,76.4,3.57,7.7,38.4,6.2,44.2,8.6,1850,36.0,1,1,0
Valle Sereno,Centro,519,535,76,21.8,899,2695,480,650,0.81,76.0,2.54,11.2,24.0,3.0,24.6,9.2,1740,34.0,0,0,0
Villa Real,Centro,426,541,83,22.0,1030,2589,480,530,0.96,75.0,1.69,10.9,31.3,5.8,18.7,8.7,1670,41.3,0,0,0
Vista Hermosa,Centro,475,595,621,24.1,950,2703,1230,780,1.13,81.7,6.54,5.0,42.1,8.1,48.5,2.5,3740,16.7,0,0,0
Bosque Alto,Sur,388,111,24,11.4,2012,1537,260,480,0.58,75.0,1.55,10.4,21.2,3.7,4.0,13.2,1250,54.5,0,0,0
Brumas,Sur,135,66,108,10.2,1912,1629,340,530,0.65,74.0,1.9,11.7,25.0,6.7,14.5,12.8,1030,48.2,0,0,0
Cumbres,Sur,485,134,465,10.3,2061,1624,590,650,0.91,76.7,3.21,6.4,31.9,11.3,36.3,7.0,1450,28.6,0,0,0
El Helecho,Sur,352,310,100,14.0,1779,2145,330,540,0.8,74.6,1.75,11.7,25.8,13.1,19.0,10.6,1300,41.4,0,0,0
Fiordo,Sur,320,344,146,17.3,1624,2315,690,720,1.02,78.7,3.65,6.5,21.2,9.9,32.6,8.5,2370,28.2,0,1,0
Isla Verde,Sur,54,207,188,11.7,1666,1960,600,660,1.2,79.6,2.83,8.3,26.6,15.0,32.3,7.0,1980,26.6,0,1,0
La Neblina,Sur,79,312,201,17.7,1746,1769,480,610,1.06,75.4,2.48,12.6,29.4,11.3,32.5,9.7,1240,41.7,0,0,0
Lago Hondo,Sur,454,97,781,9.9,2190,1776,1140,850,1.31,82.8,4.31,4.3,31.1,47.7,43.1,5.3,2500,18.6,1,0,0
Los Abetos,Sur,347,73,217,12.0,1486,1604,350,550,0.8,77.4,2.26,12.5,27.1,14.0,24.8,10.8,1500,42.3,0,0,0
Los Pinos,Sur,122,57,198,7.3,2511,1447,760,650,1.12,80.3,3.59,5.0,27.9,14.7,42.1,8.1,2260,22.1,0,0,0
Musgo,Sur,475,161,255,10.8,1946,1510,390,500,0.8,73.6,1.59,12.9,29.7,4.7,18.5,11.3,1020,52.0,0,0,0
Niebla Alta,Sur,555,166,96,10.3,2331,1621,380,610,0.96,77.5,2.28,7.2,21.6,9.2,23.8,10.6,1470,29.9,0,0,0
Puerto Frío,Sur,529,250,610,17.0,1151,1978,550,650,0.98,77.6,3.03,11.8,39.2,1.6,29.4,8.9,1540,39.9,0,1,1
Río Claro,Sur,538,330,196,12.3,1598,2085,620,610,0.87,78.0,2.79,7.9,27.7,6.3,32.0,10.7,1860,34.0,0,0,0
Robledal,Sur,348,93,52,10.5,1941,1602,360,530,0.74,76.3,1.91,10.3,25.8,3.1,4.0,9.0,1350,38.8,0,0,0
San Cristóbal del Lago,Sur,437,326,225,13.8,2116,1806,530,620,1.02,77.6,2.45,6.0,25.4,15.3,38.7,6.8,1820,25.4,0,0,0
Sauces,Sur,240,378,1233,19.2,1313,2153,1170,790,1.41,79.6,4.7,6.5,36.5,10.8,60.4,6.6,2520,21.3,1,0,0
Ventisca,Sur,108,132,166,11.6,1892,1690,360,560,0.94,75.0,2.42,10.6,22.4,6.7,27.0,12.0,1400,44.3,0,0,0
Villa Nevada,Sur,526,75,183,11.2,1998,1484,580,670,0.91,79.4,2.67,7.4,26.4,4.4,23.6,9.2,1760,31.6,0,0,0
Ventisquero,Sur,259,317,450,18.3,1565,2119,800,690,0.93,78.7,3.7,7.8,32.3,7.5,40.8,7.5,1950,30.8,0,1,0
"""

_TRANSPORTE = """\
ciudad,a_pie,bicicleta,bus,metro,auto,moto
Arenal,81,8,145,0,52,62
Bahía Seca,70,65,114,0,30,42
Cardonal,102,6,96,0,52,39
Dunas,79,5,140,0,32,85
El Salitre,78,3,144,0,70,64
Huerta Vieja,91,9,123,0,58,45
Los Cactus,90,6,95,0,34,62
Mirasol,73,18,102,0,144,26
Palmar,85,19,84,0,120,25
Piedra Blanca,50,6,131,93,71,28
Puerto Alba,28,14,115,133,90,16
Punta Coral,115,11,73,0,48,42
Río Seco,61,59,178,0,44,31
Sabanal,70,3,163,0,69,50
San Lucero,81,42,131,0,15,52
Solana,40,12,108,96,96,32
Tierra Roja,75,13,143,0,77,50
Valle Ocre,82,5,137,0,74,34
Villa Brisa,96,19,120,0,20,59
Yaguar,113,12,45,0,50,25
Altamira,83,24,78,46,48,27
Bellavista,70,10,79,0,134,26
Campo Real,98,14,75,0,80,33
Cerro Azul,78,22,115,0,80,32
Cruz Alta,86,8,125,0,54,32
El Mirador,77,32,113,0,96,25
La Capital,18,25,84,164,132,5
Las Torres,66,117,92,0,26,21
Los Robles,46,21,92,103,103,20
Monte Claro,64,17,91,0,166,13
Nueva Aurora,70,24,120,0,116,22
Pinares,69,35,149,0,51,23
Puente Viejo,72,19,149,0,88,18
Rinconada,78,44,110,0,94,22
San Andrés del Valle,99,57,39,0,59,17
Santa Inés,92,24,64,0,114,12
Tres Ríos,33,12,121,121,89,14
Valle Sereno,81,11,89,0,103,18
Villa Real,93,10,79,0,100,23
Vista Hermosa,48,18,72,0,225,12
Bosque Alto,110,12,84,0,41,14
Brumas,78,15,149,0,50,22
Cumbres,58,22,173,0,103,9
El Helecho,78,27,122,0,56,28
Fiordo,73,41,94,0,107,9
Isla Verde,75,34,112,0,98,14
La Neblina,66,19,167,0,59,25
Lago Hondo,35,60,87,100,96,5
Los Abetos,72,37,153,0,59,17
Los Pinos,58,47,93,0,130,7
Musgo,56,10,209,0,47,22
Niebla Alta,71,16,132,0,76,15
Puerto Frío,35,2,167,0,150,20
Río Claro,72,9,129,0,109,16
Robledal,75,5,90,0,109,9
San Cristóbal del Lago,63,34,133,0,98,12
Sauces,21,26,101,132,109,10
Ventisca,69,20,163,0,63,14
Villa Nevada,69,15,107,0,126,15
Ventisquero,50,27,138,0,139,10
"""

_ENCUESTA = """\
region,medio,tiempo,satisfaccion,edad
Sur,auto,>40,baja,35-54
Norte,bus,20-40,baja,18-34
Norte,bus,>40,baja,35-54
Centro,bus,20-40,media,35-54
Norte,bicicleta,20-40,media,18-34
Sur,bus,>40,baja,55+
Centro,a_pie,<20,alta,18-34
Norte,bus,>40,baja,55+
Sur,bus,>40,baja,18-34
Centro,auto,20-40,baja,35-54
Sur,a_pie,<20,alta,35-54
Centro,auto,20-40,baja,18-34
Norte,a_pie,<20,alta,35-54
Sur,a_pie,<20,alta,55+
Norte,moto,20-40,baja,35-54
Centro,bus,20-40,alta,55+
Sur,bus,20-40,media,35-54
Centro,a_pie,<20,alta,55+
Norte,moto,<20,alta,55+
Norte,a_pie,<20,media,35-54
Norte,bus,>40,baja,55+
Sur,auto,<20,alta,35-54
Norte,bus,>40,baja,55+
Centro,metro,>40,baja,55+
Sur,a_pie,<20,media,18-34
Sur,bicicleta,<20,alta,18-34
Centro,bus,20-40,media,18-34
Centro,bus,>40,baja,35-54
Norte,bus,>40,media,35-54
Centro,bus,20-40,baja,18-34
Centro,moto,20-40,media,18-34
Sur,bus,>40,baja,35-54
Centro,a_pie,20-40,alta,55+
Norte,bus,>40,media,55+
Norte,moto,<20,alta,35-54
Norte,bus,20-40,alta,35-54
Sur,bus,20-40,baja,55+
Sur,bus,>40,baja,35-54
Centro,auto,20-40,media,35-54
Sur,bicicleta,20-40,alta,55+
Norte,auto,20-40,baja,55+
Centro,auto,>40,baja,35-54
Sur,bicicleta,20-40,alta,18-34
Centro,a_pie,<20,alta,35-54
Centro,bus,20-40,media,18-34
Sur,a_pie,<20,alta,35-54
Centro,auto,20-40,baja,35-54
Norte,metro,>40,baja,35-54
Norte,bus,>40,media,55+
Centro,a_pie,<20,alta,18-34
Norte,metro,20-40,media,18-34
Sur,a_pie,<20,alta,18-34
Norte,moto,<20,alta,18-34
Norte,moto,20-40,baja,55+
Sur,auto,<20,alta,55+
Norte,a_pie,<20,alta,55+
Sur,bus,>40,baja,55+
Centro,bus,20-40,media,35-54
Sur,auto,>40,media,18-34
Centro,bus,>40,media,35-54
Sur,a_pie,<20,alta,55+
Norte,bus,20-40,baja,18-34
Centro,a_pie,20-40,media,18-34
Norte,auto,20-40,alta,35-54
Norte,bus,20-40,baja,55+
Norte,bus,20-40,media,35-54
Sur,bus,>40,baja,18-34
Norte,bicicleta,20-40,media,35-54
Centro,a_pie,<20,alta,18-34
Centro,bicicleta,20-40,baja,18-34
Norte,auto,>40,baja,55+
Centro,a_pie,<20,alta,55+
Norte,bus,20-40,media,55+
Centro,a_pie,<20,alta,18-34
Norte,bus,>40,baja,35-54
Sur,metro,20-40,media,35-54
Norte,moto,20-40,media,35-54
Norte,a_pie,20-40,alta,55+
Centro,bus,20-40,media,18-34
Norte,bus,>40,baja,18-34
Norte,a_pie,<20,alta,18-34
Sur,bus,>40,baja,35-54
Centro,bus,20-40,media,35-54
Sur,auto,20-40,media,18-34
Sur,bus,20-40,media,35-54
Centro,auto,20-40,alta,35-54
Sur,bus,20-40,media,55+
Sur,bus,>40,baja,55+
Norte,auto,20-40,alta,35-54
Centro,auto,<20,alta,35-54
Sur,auto,20-40,alta,18-34
Sur,bicicleta,20-40,alta,18-34
Norte,metro,>40,media,18-34
Centro,a_pie,<20,alta,55+
Centro,auto,20-40,baja,18-34
Centro,metro,20-40,media,18-34
Norte,metro,>40,baja,18-34
Centro,auto,20-40,baja,18-34
Centro,bus,>40,baja,18-34
Centro,bus,20-40,baja,35-54
Sur,bicicleta,<20,baja,18-34
Norte,bus,>40,baja,18-34
Sur,a_pie,20-40,alta,18-34
Sur,auto,20-40,alta,18-34
Sur,metro,>40,baja,18-34
Norte,moto,20-40,alta,35-54
Centro,a_pie,<20,alta,55+
Centro,metro,>40,baja,35-54
Centro,moto,<20,media,55+
Centro,auto,<20,alta,18-34
Norte,moto,20-40,baja,35-54
Norte,bus,20-40,media,35-54
Centro,a_pie,<20,alta,55+
Norte,bus,20-40,media,18-34
Sur,bus,>40,media,35-54
Norte,a_pie,<20,alta,35-54
Norte,auto,20-40,alta,18-34
Norte,bus,20-40,baja,55+
Centro,metro,>40,alta,55+
Sur,bus,>40,baja,18-34
Sur,bus,>40,baja,55+
Norte,bus,>40,baja,35-54
Sur,bus,20-40,baja,35-54
Sur,auto,>40,baja,55+
Norte,bus,20-40,media,18-34
Sur,a_pie,20-40,alta,18-34
Sur,bus,20-40,media,55+
Sur,auto,20-40,media,35-54
Centro,bicicleta,20-40,alta,35-54
Centro,bicicleta,20-40,media,35-54
Centro,a_pie,<20,alta,55+
Sur,a_pie,<20,alta,18-34
Norte,bus,>40,baja,55+
Sur,metro,<20,alta,55+
Norte,metro,20-40,media,55+
Centro,bus,20-40,alta,35-54
Sur,bus,<20,alta,35-54
Centro,moto,20-40,alta,35-54
Sur,moto,20-40,media,35-54
Norte,bus,20-40,media,18-34
Centro,bus,>40,baja,35-54
Norte,a_pie,<20,alta,55+
Norte,bus,>40,baja,35-54
Norte,a_pie,<20,alta,35-54
Sur,bus,20-40,media,35-54
Norte,bus,>40,baja,35-54
Sur,bus,>40,baja,18-34
Norte,bus,>40,baja,55+
Norte,bus,20-40,baja,18-34
Norte,auto,20-40,media,55+
Norte,metro,20-40,media,35-54
Norte,metro,>40,baja,35-54
Norte,bus,20-40,baja,35-54
Centro,auto,>40,baja,35-54
Centro,bicicleta,20-40,alta,18-34
Centro,auto,>40,baja,18-34
Norte,metro,>40,baja,35-54
Sur,auto,20-40,media,35-54
Norte,bus,20-40,media,18-34
Norte,bus,>40,baja,55+
Centro,auto,20-40,media,35-54
Centro,a_pie,<20,alta,35-54
Centro,a_pie,<20,alta,18-34
Norte,auto,20-40,alta,18-34
Norte,bus,20-40,baja,35-54
Norte,auto,20-40,baja,35-54
Norte,bus,>40,baja,35-54
Centro,a_pie,20-40,media,18-34
Norte,a_pie,20-40,baja,18-34
Sur,bus,20-40,baja,18-34
Norte,a_pie,20-40,media,18-34
Centro,bus,>40,baja,35-54
Sur,metro,>40,media,35-54
Centro,auto,20-40,alta,18-34
Norte,bus,>40,baja,35-54
Norte,moto,20-40,alta,55+
Norte,bus,>40,baja,35-54
Sur,metro,20-40,media,35-54
Norte,bicicleta,20-40,media,35-54
Sur,auto,>40,baja,55+
Centro,bus,>40,baja,18-34
Centro,a_pie,20-40,alta,18-34
Sur,a_pie,<20,media,55+
Norte,bus,20-40,baja,35-54
Sur,bicicleta,20-40,media,18-34
Sur,auto,20-40,baja,35-54
Norte,bus,>40,baja,35-54
Norte,bus,20-40,media,18-34
Norte,auto,20-40,baja,35-54
Sur,bus,>40,media,18-34
Sur,bus,>40,media,35-54
Norte,moto,20-40,alta,35-54
Sur,bus,>40,alta,55+
Sur,auto,20-40,alta,55+
Centro,metro,<20,media,18-34
Sur,bus,>40,baja,35-54
Norte,auto,20-40,media,35-54
Norte,bus,>40,baja,35-54
Centro,bicicleta,<20,alta,18-34
Sur,bicicleta,20-40,baja,18-34
Sur,bus,>40,baja,55+
Norte,bus,>40,baja,18-34
Norte,moto,20-40,alta,18-34
Norte,bus,20-40,baja,18-34
Norte,a_pie,<20,alta,35-54
Norte,auto,20-40,media,18-34
Norte,auto,>40,baja,18-34
Norte,a_pie,<20,alta,18-34
Sur,bus,>40,baja,18-34
Norte,moto,20-40,baja,35-54
Centro,bus,>40,baja,55+
Norte,bus,>40,baja,18-34
Sur,bus,>40,baja,35-54
Norte,bus,>40,baja,18-34
Centro,auto,20-40,baja,55+
Centro,moto,20-40,alta,35-54
Sur,auto,20-40,baja,35-54
Centro,auto,>40,media,18-34
Norte,bus,20-40,media,18-34
Sur,auto,20-40,alta,18-34
Centro,metro,20-40,alta,35-54
Sur,auto,20-40,media,35-54
Norte,bus,>40,baja,18-34
Centro,bus,>40,baja,55+
Sur,auto,>40,baja,18-34
Centro,bus,20-40,alta,18-34
Norte,bus,>40,baja,55+
Centro,auto,20-40,baja,18-34
Norte,bus,>40,baja,35-54
Sur,auto,20-40,alta,55+
Centro,moto,<20,alta,35-54
Centro,metro,>40,baja,18-34
Centro,metro,20-40,baja,35-54
Sur,bus,>40,baja,55+
Sur,moto,<20,media,35-54
Centro,a_pie,<20,alta,35-54
Centro,metro,>40,media,55+
Norte,a_pie,<20,alta,55+
Sur,bus,20-40,baja,35-54
Norte,auto,20-40,alta,35-54
Norte,metro,>40,baja,55+
Centro,metro,>40,media,35-54
Norte,metro,>40,baja,35-54
Sur,bus,20-40,baja,18-34
Norte,bus,20-40,media,18-34
Sur,bus,20-40,baja,18-34
Sur,bicicleta,<20,alta,18-34
Centro,auto,>40,baja,35-54
Sur,bus,>40,baja,35-54
Norte,bus,20-40,baja,35-54
Centro,auto,20-40,baja,18-34
Sur,a_pie,<20,alta,18-34
Centro,bus,>40,baja,18-34
Norte,metro,20-40,baja,35-54
Norte,bus,>40,baja,18-34
Centro,auto,20-40,baja,18-34
Centro,a_pie,20-40,baja,18-34
Norte,a_pie,<20,alta,35-54
Norte,moto,20-40,alta,35-54
Centro,auto,<20,alta,35-54
Sur,bus,>40,baja,55+
Norte,a_pie,20-40,alta,35-54
Sur,bus,>40,media,18-34
Centro,bus,20-40,media,18-34
Centro,bus,>40,media,55+
Centro,bus,>40,baja,35-54
Norte,a_pie,<20,alta,35-54
Centro,bicicleta,20-40,alta,18-34
Norte,auto,20-40,alta,18-34
Centro,a_pie,<20,alta,35-54
Sur,bus,>40,baja,35-54
Centro,auto,20-40,baja,35-54
Centro,auto,<20,alta,55+
Centro,bus,>40,baja,35-54
Centro,auto,20-40,baja,35-54
Norte,bus,20-40,baja,55+
Norte,auto,<20,alta,18-34
Centro,metro,<20,media,55+
Norte,auto,20-40,media,35-54
Norte,bus,>40,baja,18-34
Norte,auto,>40,baja,35-54
Centro,bus,>40,baja,18-34
Sur,metro,>40,media,55+
Centro,bus,>40,baja,55+
Norte,a_pie,20-40,media,35-54
Centro,auto,20-40,baja,55+
Sur,auto,20-40,media,35-54
Sur,moto,20-40,media,18-34
Norte,bus,>40,baja,55+
Centro,auto,20-40,baja,35-54
Norte,bus,>40,baja,35-54
Sur,a_pie,<20,alta,18-34
Norte,auto,20-40,media,18-34
Norte,a_pie,<20,media,35-54
Sur,auto,>40,baja,18-34
Centro,metro,>40,media,18-34
Norte,moto,>40,baja,55+
Norte,metro,>40,baja,18-34
Norte,bicicleta,20-40,media,35-54
Norte,bus,20-40,baja,55+
Norte,a_pie,<20,alta,35-54
Sur,bus,20-40,baja,18-34
Norte,auto,<20,alta,35-54
Sur,bus,20-40,alta,35-54
Centro,bicicleta,20-40,media,18-34
Norte,bus,>40,baja,18-34
Sur,bus,20-40,baja,35-54
Centro,auto,>40,media,35-54
Sur,a_pie,20-40,baja,18-34
Norte,bus,20-40,baja,18-34
Norte,a_pie,<20,alta,18-34
Sur,auto,20-40,media,18-34
Norte,bus,20-40,media,18-34
Norte,bus,20-40,baja,18-34
Centro,bus,20-40,media,55+
Norte,bus,20-40,alta,35-54
Norte,moto,<20,alta,18-34
Centro,auto,20-40,alta,35-54
Centro,a_pie,20-40,media,55+
Norte,bus,>40,media,35-54
Norte,bus,>40,baja,35-54
Centro,bus,>40,baja,18-34
Centro,auto,20-40,media,35-54
Sur,bus,>40,media,35-54
Norte,auto,20-40,media,35-54
Centro,bus,>40,baja,35-54
Norte,a_pie,20-40,alta,18-34
Norte,bus,>40,baja,35-54
Norte,moto,>40,baja,18-34
Sur,bus,20-40,baja,35-54
Sur,bus,>40,baja,18-34
Centro,a_pie,<20,baja,55+
Norte,bus,20-40,media,35-54
Sur,bus,>40,baja,55+
Centro,auto,20-40,media,55+
Sur,moto,<20,alta,18-34
Centro,moto,>40,baja,18-34
Centro,bus,20-40,baja,55+
Sur,moto,<20,alta,55+
Centro,bicicleta,<20,media,55+
Centro,auto,20-40,media,35-54
Norte,bicicleta,20-40,media,18-34
Norte,moto,20-40,baja,35-54
Sur,bus,20-40,alta,18-34
Centro,auto,20-40,media,35-54
Centro,auto,20-40,alta,35-54
Norte,a_pie,<20,alta,35-54
Norte,moto,<20,alta,18-34
Sur,bus,>40,baja,55+
Centro,auto,20-40,baja,55+
Sur,auto,20-40,baja,35-54
Norte,moto,<20,alta,35-54
Sur,a_pie,20-40,baja,55+
Norte,auto,>40,media,55+
Centro,metro,>40,baja,35-54
Centro,metro,20-40,media,55+
Centro,metro,20-40,baja,18-34
Norte,bus,>40,baja,35-54
Centro,bus,20-40,baja,18-34
Centro,moto,20-40,media,18-34
Norte,bus,>40,baja,18-34
Sur,auto,20-40,media,18-34
Centro,bus,20-40,baja,35-54
Sur,auto,20-40,media,18-34
Centro,a_pie,20-40,media,35-54
Centro,auto,<20,alta,18-34
Norte,metro,20-40,media,18-34
Centro,auto,20-40,baja,18-34
Sur,bus,>40,media,35-54
Norte,bus,20-40,alta,18-34
Norte,bicicleta,20-40,alta,18-34
Norte,a_pie,<20,media,35-54
Sur,auto,20-40,media,18-34
Centro,metro,20-40,media,55+
Centro,auto,20-40,alta,35-54
Centro,bus,>40,baja,55+
Centro,bus,>40,baja,55+
Centro,bicicleta,20-40,alta,18-34
Norte,bus,>40,baja,18-34
Sur,auto,20-40,alta,55+
Sur,bus,>40,baja,35-54
Centro,metro,>40,baja,35-54
Sur,a_pie,20-40,alta,55+
Sur,bus,>40,baja,35-54
Sur,bus,>40,baja,55+
Sur,bicicleta,<20,alta,18-34
Norte,metro,>40,baja,18-34
Sur,bicicleta,<20,alta,35-54
Sur,auto,20-40,baja,55+
Centro,auto,20-40,alta,18-34
Norte,moto,>40,media,55+
Sur,auto,20-40,media,55+
Sur,a_pie,<20,media,35-54
Centro,moto,<20,alta,18-34
Centro,bus,20-40,alta,35-54
Sur,a_pie,<20,alta,35-54
Centro,bicicleta,<20,alta,18-34
Centro,a_pie,<20,baja,55+
Norte,bus,>40,baja,35-54
Norte,bus,>40,baja,55+
Centro,auto,20-40,media,35-54
Norte,a_pie,<20,alta,55+
Sur,bus,>40,baja,35-54
Centro,auto,<20,alta,35-54
Norte,auto,>40,baja,35-54
Centro,auto,>40,baja,35-54
Sur,a_pie,20-40,media,55+
Sur,a_pie,<20,alta,35-54
Centro,a_pie,20-40,baja,18-34
Norte,bus,>40,baja,35-54
Norte,bus,>40,baja,55+
Sur,bus,20-40,media,18-34
Norte,auto,20-40,media,55+
Sur,bus,>40,baja,55+
Centro,bus,>40,baja,35-54
Centro,auto,<20,media,35-54
Norte,a_pie,<20,alta,18-34
Centro,bicicleta,<20,media,55+
Sur,auto,20-40,media,55+
Centro,metro,20-40,media,35-54
Sur,bus,>40,media,35-54
Sur,bus,>40,baja,35-54
Norte,a_pie,<20,alta,18-34
Norte,bus,>40,baja,18-34
Centro,bus,>40,baja,35-54
Sur,bus,20-40,baja,55+
Centro,bus,>40,baja,35-54
Norte,bus,20-40,media,18-34
Norte,a_pie,20-40,media,35-54
Sur,bicicleta,20-40,alta,18-34
Sur,a_pie,<20,alta,35-54
Norte,auto,<20,alta,18-34
Centro,auto,20-40,baja,55+
Sur,metro,>40,media,35-54
Centro,a_pie,<20,alta,55+
Norte,auto,>40,baja,18-34
Centro,bus,>40,baja,18-34
Centro,a_pie,<20,alta,35-54
Sur,bicicleta,<20,alta,18-34
Centro,auto,20-40,baja,35-54
Centro,metro,>40,baja,55+
Sur,bus,20-40,alta,35-54
Norte,a_pie,<20,alta,18-34
Sur,a_pie,20-40,baja,18-34
Norte,a_pie,<20,alta,35-54
Sur,bus,>40,baja,35-54
Sur,auto,20-40,alta,35-54
Norte,a_pie,<20,media,18-34
Centro,auto,20-40,alta,55+
Norte,auto,>40,baja,35-54
Sur,bicicleta,20-40,alta,55+
Norte,moto,20-40,media,18-34
Sur,a_pie,<20,media,55+
Sur,auto,20-40,alta,18-34
Sur,bicicleta,20-40,media,18-34
Sur,bus,20-40,baja,18-34
Norte,bus,>40,baja,18-34
Centro,bus,20-40,media,35-54
Norte,bus,>40,baja,18-34
Norte,bus,20-40,baja,18-34
Sur,metro,20-40,media,55+
Norte,moto,<20,alta,55+
Norte,bus,>40,media,18-34
Norte,bus,20-40,baja,35-54
Sur,auto,20-40,alta,35-54
Centro,a_pie,<20,alta,18-34
Norte,bus,20-40,media,35-54
Sur,bicicleta,<20,alta,18-34
Sur,auto,>40,baja,35-54
Norte,moto,20-40,baja,35-54
Centro,auto,20-40,baja,18-34
Sur,bus,20-40,baja,55+
Centro,bus,>40,baja,35-54
Norte,bus,20-40,baja,55+
Norte,a_pie,<20,media,35-54
Centro,bus,>40,baja,18-34
Sur,bus,20-40,baja,35-54
Norte,a_pie,20-40,media,35-54
Norte,a_pie,<20,media,18-34
Centro,bus,<20,media,18-34
Norte,moto,20-40,alta,18-34
Norte,moto,<20,alta,35-54
Norte,auto,>40,media,35-54
Centro,a_pie,<20,alta,18-34
Centro,auto,20-40,alta,18-34
Sur,bus,>40,baja,55+
Norte,bus,>40,baja,55+
Norte,auto,20-40,baja,35-54
Sur,moto,<20,media,35-54
Centro,bus,>40,baja,35-54
Norte,bus,20-40,alta,18-34
Norte,bus,<20,alta,55+
Sur,a_pie,<20,alta,55+
Norte,auto,20-40,media,18-34
Norte,bus,>40,baja,18-34
Norte,auto,20-40,media,55+
Sur,bus,>40,baja,18-34
Centro,bicicleta,<20,alta,18-34
Sur,bus,>40,baja,35-54
Sur,bicicleta,<20,alta,18-34
"""

_CARRETERAS = """\
ciudad,Puerto Alba,Solana,Cardonal,Río Seco,La Capital,Tres Ríos,Valle Sereno,Los Robles,Puerto Frío,Brumas,Fiordo,Lago Hondo
Puerto Alba,0,160,60,460,685,980,620,345,1045,1280,950,1085
Solana,160,0,120,295,680,845,585,315,860,1295,800,1025
Cardonal,60,120,0,430,675,895,565,310,980,1200,815,1095
Río Seco,460,295,430,0,285,535,525,310,875,880,655,1020
La Capital,685,680,675,285,0,230,385,420,680,665,350,645
Tres Ríos,980,845,895,535,230,0,555,580,755,485,380,675
Valle Sereno,620,585,565,525,385,555,0,275,320,710,325,510
Los Robles,345,315,310,310,420,580,275,0,720,1020,510,845
Puerto Frío,1045,860,980,875,680,755,320,720,0,525,315,190
Brumas,1280,1295,1200,880,665,485,710,1020,525,0,460,410
Fiordo,950,800,815,655,350,380,325,510,315,460,0,385
Lago Hondo,1085,1025,1095,1020,645,675,510,845,190,410,385,0
"""


def ciudades():
    """Las 60 ciudades: región, coordenadas, población, 15 indicadores y metro, puerto y capital regional."""
    return pd.read_csv(StringIO(_CIUDADES))


def indicadores():
    """Los nombres de las 15 columnas de indicadores, en el orden del curso."""
    return [c for c, *_ in INDICADORES]


def transporte():
    """Tabla de contingencia 60 x 6: personas encuestadas por ciudad y medio principal para ir al trabajo."""
    return pd.read_csv(StringIO(_TRANSPORTE), index_col="ciudad")


def encuesta():
    """Encuesta a 500 residentes: región, medio, tiempo de viaje, satisfacción con el transporte y edad."""
    return pd.read_csv(StringIO(_ENCUESTA), dtype=str)


def carreteras():
    """Distancias por carretera (km) entre 12 ciudades."""
    return pd.read_csv(StringIO(_CARRETERAS), index_col="ciudad")


if __name__ == "__main__":
    df = ciudades()
    print(df.shape, "ciudades;", transporte().values.sum(), "encuestados de movilidad;", len(encuesta()), "residentes")
