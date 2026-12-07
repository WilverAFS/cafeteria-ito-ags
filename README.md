# Optimización de la cafetería del ITO mediante AGS

Proyecto en Python para optimizar la distribución de mesas y sillas en la cafetería del Instituto Tecnológico de Oaxaca mediante un Algoritmo Genético Simple personalizado.

## Objetivo

Maximizar el número de sillas utilizables respetando obstáculos, puertas, áreas de seguridad, fila de comensales y rutas de circulación. En caso de empate, se prefiere la solución que utilice menos mesas.

## Modelo inicial

- Cafetería aproximada: 10 x 9 m.
- Cuadrícula: 10 x 10 cm.
- Mesas cuadradas configurables, inicialmente de 90 cm por lado.
- Hasta cuatro sillas por mesa, una por cada lado libre.
- Pasillo principal fijo de 2 m, de puerta a puerta y conectado con la fila.
- Pasillos secundarios de 70 cm.
- Dimensiones y coordenadas configurables.

## Estado

Estructura inicial del proyecto. La primera etapa implementará configuración, geometría, obstáculos, mesas, sillas y validación de colisiones antes del ciclo genético completo.
