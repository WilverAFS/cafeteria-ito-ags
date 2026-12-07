# Optimización de la cafetería del ITO mediante AGS

Primera versión completa de un programa en Python que busca maximizar las sillas utilizables en la cafetería del Instituto Tecnológico de Oaxaca. En empates, prefiere la solución con menos mesas.

> Las medidas, coordenadas y resultados actuales son aproximados. No sustituyen un levantamiento arquitectónico ni una validación de seguridad. Cuando existan mediciones reales, deben actualizarse en `config.py`.

## Funcionalidades

- Cuadrícula configurable de 10 cm.
- Obstáculos, puertas, áreas de seguridad y pasillo principal.
- Mesas cuadradas y sillas funcionales automáticas.
- Fila de cuatro bloques conectada al mostrador.
- Pasillos secundarios de 70 cm y conectividad mediante BFS.
- AGS con torneo, cruzamiento uniforme, siete mutaciones, reparación y elitismo.
- Terminación por generaciones o estancamiento.
- Semillas reproducibles.
- Visualización final y gráfica de evolución.
- Exportación de métricas a CSV y JSON.
- Experimentos con varias semillas.

## Instalación

Requiere Python 3.12 o compatible.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

En Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Ejecutar pruebas

```bash
pytest -q
```

## Ejecutar una optimización

```bash
python main.py optimize --seed 7 --population 30 --generations 20 --stagnation 3
```

Genera por defecto:

- `outputs/mejor_solucion.png`
- `outputs/metricas.json`

## Ejecutar experimentos

```bash
python main.py experiment --runs 5 --seed-start 10 --population 30 --generations 20
```

Genera:

- `outputs/experimentos.csv`
- `outputs/experimentos.json`
- `outputs/mejor_experimento.png`

Los experimentos comparan ejecuciones del propio AGS. No calculan una mejora respecto a la distribución real porque todavía no existe una medición confiable de la capacidad actual.

## Configuración

`config.py` concentra:

- Dimensiones de cafetería, mesas y sillas.
- Anchos de pasillos y áreas de puertas.
- Coordenadas aproximadas del plano.
- Tamaño de población y rango inicial de mesas.
- Probabilidades de cruzamiento y mutación.
- Elitismo, generaciones y estancamiento.

## Estructura

- `geometry/`: plano, colisiones, fila y accesibilidad.
- `models/`: elementos físicos e individuo.
- `genetic/`: población, evaluación, operadores, reparación y ciclo del AGS.
- `experiments/`: ejecución múltiple y reportes.
- `visualization/`: planos y gráfica de evolución.
- `tests/`: pruebas geométricas, genéticas, de rendimiento, reportes y visualización.

## Métricas

Cada ejecución registra:

- Semilla.
- Validez de la mejor solución.
- Sillas utilizables.
- Mesas activas.
- Generaciones ejecutadas.
- Generación de la mejor solución.
- Motivo de terminación.
- Tiempo de ejecución.
- Individuos válidos en la última generación.

## Limitaciones

- El AGS no garantiza el óptimo global.
- Las dimensiones actuales son aproximadas.
- La movilidad se simplifica mediante una cuadrícula y máscaras de holgura.
- No se simulan personas en movimiento ni tiempos de espera.
- No se incluyen otros muebles o equipos no representados.
- La propuesta debe verificarse físicamente antes de aplicarse.

Consulta `EspecificacionesProyectoAGS.md` para el planteamiento completo.
