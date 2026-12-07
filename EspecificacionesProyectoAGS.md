# Especificaciones actualizadas del proyecto

## Optimización de la distribución de mesas y sillas en la cafetería del ITO mediante un Algoritmo Genético Simple

## 1\. Información general

**Nombre del proyecto:** Optimización de la distribución de mesas y sillas en la cafetería del Instituto Tecnológico de Oaxaca mediante un Algoritmo Genético Simple para maximizar la capacidad de ocupación.

**Lenguaje de implementación:** Python.

**Técnica principal:** Algoritmo Genético Simple personalizado.

**Representación espacial:** Plano bidimensional dividido en una cuadrícula discreta de 10 × 10 cm.

**Estado de las medidas:** Aproximadas, parametrizadas y sustituibles cuando se obtengan mediciones reales.

---

## 2\. Descripción general

El proyecto desarrollará un programa en Python que determine una distribución eficiente de mesas y sillas dentro del área de comedor de la cafetería del Instituto Tecnológico de Oaxaca.

El edificio ya está construido y no se modificarán sus elementos estructurales o funcionales. El problema se limita a colocar mesas cuadradas y generar automáticamente las sillas que puedan utilizarse alrededor de ellas, respetando obstáculos, puertas, áreas de seguridad, fila de comensales y rutas de circulación.

La mejor distribución será aquella que tenga el mayor número de sillas utilizables. Cuando dos soluciones tengan la misma cantidad de sillas, se preferirá la que utilice menos mesas.

---

## 3\. Objetivo general

Desarrollar un modelo de optimización basado en un Algoritmo Genético Simple que encuentre una distribución válida de mesas y sillas en la cafetería del ITO, maximizando el número de sillas utilizables y respetando los obstáculos, las áreas de seguridad y la conectividad de los pasillos hacia las salidas y zonas de servicio.

---

## 4\. Alcance de la primera versión

La primera versión incluirá:

- Plano aproximado y configurable de la cafetería.
- Obstáculos fijos y áreas de seguridad.
- Un solo tipo de mesa cuadrada.
- Sillas generadas automáticamente.
- Mesas individuales o agrupadas por lados completos.
- Rectángulos funcionales para las sillas.
- Pasillo principal predefinido.
- Pasillos secundarios validados sobre el espacio transitable.
- Fila de comensales configurable mediante cuatro bloques.
- Validación de colisiones y conectividad.
- AGS con selección, cruzamiento, mutación, elitismo y reparación.
- Visualización de la mejor solución mediante Matplotlib.

No incluirá:

- Cambios estructurales del edificio.
- Otros tipos de mesas.
- Refrigeradores, estanterías u otros muebles no representados.
- Simulación dinámica de personas.
- Cálculo de tiempos de espera.
- Validación arquitectónica o normativa definitiva.

---

## 5\. Modelo espacial

### 5.1 Dimensiones iniciales

- Cafetería: 28 × 20 m.
- Resolución: 10 × 10 cm por celda.
- Matriz inicial: 200 × 280 celdas (200 de ancho por 280 de largo).
- Total: 56,000 celdas.

Las dimensiones se convertirán mediante redondeo hacia arriba:

`celdas = techo(dimension_cm / tamaño_celda_cm)`

### 5.2 Parámetros configurables

Se definirán al inicio del programa:

- Largo y ancho de la cafetería.
- Tamaño de celda.
- Dimensiones de mesa y silla.
- Profundidad funcional de la silla.
- Dimensiones y coordenadas de obstáculos.
- Posición y dimensiones de puertas.
- Rectángulos de seguridad.
- Segmentos del pasillo principal.
- Ancho de pasillos secundarios.
- Parámetros del AGS.

---

## 6\. Elementos fijos

Se consideran obstáculos inamovibles:

- Cocina (12 × 6 m).
- Baños (8 × 6 m).
- Área de platos sucios.
- Ventana del mostrador.
- Área de entrega.
- Ocho pilares.
- Puertas exteriores e interiores.
- Rectángulos de seguridad frente a puertas.
- Límites de la cafetería.

La cocina y los baños ocupan juntos el muro inferior de la cafetería y suman sus 20 m de ancho. El mostrador no es un bloque: está integrado con la cocina y se representa como una ventana de 4 m de ancho en el muro norte de la cocina, centrada frente a la puerta norte. La fila debe llegar a esa ventana y el frente debe quedar libre para poder acceder.

Los pilares miden aproximadamente 55 × 30 cm y se representarán como regiones de 6 × 3 celdas en la cuadrícula (el ancho de 55 cm se redondea a 60 cm por la conversión a celdas de 10 cm).

Las puertas exteriores tendrán un ancho de 150 cm y un área libre de 2 × 2 m. Las puertas interiores conservan su ancho de 60 cm y tendrán un área libre de 1.5 × 1.5 m. No se simulará el arco de apertura; se utilizará un rectángulo de seguridad.

Las puertas exteriores y la puerta del baño serán de uso de los comensales. Las puertas interiores asociadas con cocina y zonas de trabajo se considerarán inicialmente de uso del personal.

---

## 7\. Pasillo principal

El pasillo principal será una región fija y predefinida a partir del plano actualizado. Su recorrido aproximado irá de una puerta exterior a la puerta exterior ubicada en el extremo opuesto del comedor.

El corredor contará con una conexión o ramificación hacia la fila de comensales, la ventana del mostrador y el área de entrega.

### 7.1 Reglas del pasillo principal

- Tendrá un ancho mínimo configurable de 1.5 m, equivalente inicialmente a 15 celdas.
- Sus segmentos formarán un corredor continuo de puerta exterior a puerta exterior.
- La conexión hacia la fila deberá permanecer unida al corredor principal.
- No podrá ser ocupado por mesas, sillas, rectángulos funcionales ni bloques de la fila.
- Deberá conservarse transitable después de colocar el mobiliario.
- Su posición y sus segmentos rectangulares se almacenarán en la configuración.
- El AGS no diseñará ni moverá el pasillo principal en la primera versión.
- Su borde sur se conserva en el 67% del largo de la cafetería, para que la fila de cuatro bloques alcance desde la ventana del mostrador hasta el pasillo.

El ancho mostrado gráficamente en el plano es ilustrativo. En el programa se aplicará el valor configurado de 1.5 m.

---

## 8\. Pasillos secundarios y acceso

Los pasillos secundarios tendrán un ancho mínimo de 70 cm, equivalente a 7 celdas.

Cada silla contabilizada como utilizable deberá tener frente a ella una celda de acceso conectada con una región transitable de por lo menos 70 cm de ancho. Esta región deberá conducir al pasillo principal.

La conectividad se verificará sobre la cuadrícula mediante búsqueda en anchura u otro recorrido equivalente.

Se comprobará:

1. Continuidad del pasillo principal entre las dos puertas exteriores.
2. Conexión del pasillo principal con la fila.
3. Acceso a las zonas de servicio.
4. Acceso desde las sillas utilizables hacia un pasillo secundario.
5. Conexión de los pasillos secundarios con el principal.
6. Conservación de los anchos mínimos.

---

## 9\. Modelo de mesas

- Todas las mesas serán cuadradas e iguales.
- Lado inicial: 80 cm.
- La dimensión será configurable.
- No se almacenará orientación, pues no cambia la geometría.
- Cada mesa se representará mediante `(x, y, activa)`.
- Cada mesa activa deberá tener por lo menos una silla utilizable.

Dos mesas podrán unirse cuando sus bordes estén en contacto completo. Los lados compartidos quedarán ocupados y no generarán sillas.

Una unión válida no se considerará colisión. Una superposición de áreas sí invalidará la solución.

---

## 10\. Modelo de sillas

Las sillas se generarán automáticamente alrededor de cada mesa, con un máximo de una silla por lado.

Valores provisionales:

- Ancho físico: 50 cm.
- Profundidad física: 50 cm.
- Profundidad funcional total desde el borde de la mesa: 90 cm.

Una silla será utilizable si:

1. Su lado de mesa está libre.
2. No corresponde a un lado compartido entre mesas.
3. Permanece dentro de los límites.
4. No invade obstáculos o áreas de seguridad.
5. No invade el pasillo principal ni la fila.
6. No colisiona con otra mesa.
7. Su rectángulo funcional no se superpone con otro rectángulo funcional.
8. Tiene acceso a un pasillo secundario válido.

Los rectángulos funcionales de sillas diferentes no podrán superponerse en la primera versión.

Una mesa sin sillas utilizables será desactivada, retirada o reubicada durante la reparación.

---

## 11\. Fila de comensales

La fila estará formada por cuatro bloques de 1 × 1 m.

Reglas:

- Los cuatro bloques deberán permanecer conectados por sus lados.
- La figura deberá representar una trayectoria sin bifurcaciones.
- Se admitirán formas rectas, en L o trayectorias con dos giros.
- No se admitirá la configuración cuadrada de 2 × 2 bloques.
- Dos bloques tendrán un solo vecino y los bloques internos tendrán como máximo dos vecinos.
- Uno de los extremos deberá llegar a la ventana del mostrador.
- La fila deberá conectarse con el pasillo principal.
- No podrá intersectar obstáculos, mesas, sillas, puertas o pasillos reservados.

Las configuraciones válidas de la fila se generarán antes de ejecutar el AGS de mesas. El AGS se ejecutará para las configuraciones viables y al final se escogerá la mejor combinación.

---

## 12\. Representación genética

Se utilizarán genes enteros y un cromosoma de longitud fija.

Cada gen representará una mesa:

`mesa_i = (x, y, activa)`

Se utilizará inicialmente un máximo configurable de 100 genes de mesa. Este valor es un límite computacional, no una cantidad física disponible. Los genes no utilizados permanecerán inactivos.

Las sillas no se codificarán; se calcularán durante la evaluación.

---

## 13\. Restricciones duras

Un individuo será inválido si:

1. Una mesa sale de los límites.
2. Dos mesas se superponen.
3. Una mesa invade un obstáculo.
4. Una mesa invade un área de seguridad.
5. Una mesa invade la fila o un pasillo reservado.
6. Una silla sale de los límites.
7. Una silla invade un obstáculo o región incompatible.
8. Un rectángulo funcional se superpone con otro.
9. Una mesa activa no conserva ninguna silla utilizable.
10. La fila está fragmentada o no llega a la ventana del mostrador.
11. Se bloquea el pasillo principal.
12. Se pierde la conexión entre una silla utilizable, un pasillo secundario y el principal.
13. No existe continuidad entre las dos puertas exteriores.

---

## 14\. Función de aptitud

La evaluación será jerárquica:

1. Maximizar sillas utilizables.
2. En caso de empate, minimizar mesas activas.

`aptitud = (sillas_utilizables, -mesas_activas)`

La evaluación también guardará:

- Estado válido o inválido.
- Sillas utilizables.
- Mesas activas.
- Lista de infracciones.
- Aptitud jerárquica.

Los individuos inválidos tendrán una aptitud inferior a cualquier individuo válido.

---

## 15\. Reparación y evaluación

Flujo:

1. Crear, cruzar o mutar el individuo.
2. Intentar reparar las posiciones inválidas.
3. Validar nuevamente el individuo.
4. Calcular la aptitud únicamente si es válido.
5. Asignar aptitud inválida cuando la reparación no sea posible.

La reparación podrá:

- Eliminar posiciones duplicadas.
- Desactivar mesas fuera de límites.
- Retirar mesas que invadan obstáculos, puertas, fila o pasillos.
- Eliminar mesas sin sillas utilizables.
- Reubicar mesas cuando exista una posición válida.
- Retirar mesas que interrumpan la conectividad.

La última evaluación de la reparación se guarda junto al individuo (por su firma) para no repetir el mismo cálculo al evaluar su aptitud.

---

## 16\. Operadores del AGS

### Selección

Selección por torneo con tamaño configurable.

### Cruzamiento

Cruzamiento uniforme por genes de mesa, seguido de reparación.

### Mutación

Podrá:

- Mover una mesa una o varias celdas.
- Reubicar una mesa.
- Activar o desactivar una mesa.
- Acercar mesas para agruparlas.
- Separar mesas agrupadas.
- Intercambiar posiciones.

### Elitismo

Se conservará una cantidad configurable de los mejores individuos.

### Terminación

El proceso finalizará al alcanzar el máximo de generaciones o el límite de generaciones consecutivas sin mejora.

Ambos valores los podrá definir manualmente el usuario. Por defecto se usarán 20 generaciones totales y un límite de 3 generaciones consecutivas sin mejora, para cuidar que el tiempo de procesamiento no sea muy grande. Posteriormente se podrán probar cantidades mayores para mejorar la precisión de la respuesta.

---

## 17\. Parámetros iniciales

```Python
CAFETERIA_LENGTH_CM = 2800
CAFETERIA_WIDTH_CM = 2000
CELL_SIZE_CM = 10

TABLE_SIDE_CM = 80
CHAIR_WIDTH_CM = 50
CHAIR_DEPTH_CM = 50
CHAIR_FUNCTIONAL_DEPTH_CM = 90

MAIN_AISLE_WIDTH_CM = 150
SECONDARY_AISLE_WIDTH_CM = 70

EXTERNAL_DOOR_CLEARANCE_CM = 200
INTERNAL_DOOR_CLEARANCE_CM = 150

QUEUE_BLOCK_SIDE_CM = 100
QUEUE_BLOCK_COUNT = 4

MAX_TABLE_GENES = 100

MAX_GENERATIONS = 20
STAGNATION_LIMIT = 3
```

Todos estos valores serán modificables.

---

## 18\. Arquitectura inicial

```PlainText
cafeteria_optimizer/
├── main.py
├── config.py
├── models/
│   ├── rectangle.py
│   ├── obstacle.py
│   ├── table.py
│   ├── chair.py
│   ├── door.py
│   ├── aisle.py
│   ├── queue.py
│   └── individual.py
├── geometry/
│   ├── grid.py
│   ├── collision.py
│   ├── accessibility.py
│   └── queue_generator.py
├── genetic/
│   ├── population.py
│   ├── fitness.py
│   ├── selection.py
│   ├── crossover.py
│   ├── mutation.py
│   ├── repair.py
│   └── algorithm.py
├── visualization/
│   └── plot_layout.py
└── tests/
    ├── test_grid.py
    ├── test_collision.py
    ├── test_tables.py
    ├── test_chairs.py
    ├── test_queue.py
    └── test_accessibility.py
```

---

## 19\. Orden de desarrollo

1. Crear la configuración.
2. Implementar cuadrícula y conversiones.
3. Registrar límites y obstáculos.
4. Modelar puertas y áreas de seguridad.
5. Modelar el pasillo principal según el plano actualizado.
6. Implementar mesas y colisiones.
7. Detectar agrupaciones y lados compartidos.
8. Generar y validar sillas.
9. Incorporar rectángulos funcionales.
10. Generar variantes válidas de la fila.
11. Validar pasillos secundarios y conectividad.
12. Crear individuo, evaluación y reparación.
13. Implementar población inicial.
14. Implementar selección, cruzamiento y mutación.
15. Incorporar elitismo y terminación.
16. Crear visualización.
17. Ejecutar pruebas con varias semillas.

---

## 20\. Criterio de aceptación

La primera versión será funcional cuando pueda:

1. Cargar una configuración aproximada.
2. Dibujar límites y obstáculos.
3. Representar el pasillo principal de puerta a puerta y su conexión con la fila.
4. Generar distribuciones de mesas.
5. Detectar mesas agrupadas y lados ocupados.
6. Generar únicamente sillas utilizables.
7. Rechazar colisiones.
8. Mantener libres puertas, pasillo principal y fila.
9. Validar acceso secundario desde las sillas.
10. Ejecutar el ciclo completo del AGS.
11. Mostrar la mejor solución.
12. Reportar sillas, mesas, aptitud y semilla.

---

## 21\. Conclusión

Las especificaciones son suficientes para comenzar la codificación inicial. El primer componente a desarrollar será el motor geométrico, seguido del validador de sillas, pasillos y conectividad. El ciclo genético se integrará después de comprobar que la evaluación espacial funciona correctamente.

