# Guía de instalación y ejecución — Cafeteria ITO AGS

Primera versión entregable. Probado en instalación limpia (venv nuevo, 52/52 pruebas en verde).

## 1. Qué necesitas instalado antes

- **Ubuntu** (cualquier versión reciente, 22.04 o 24.04).
- **Python 3.12 o superior.** Compruébalo con:
  ```bash
  python3 --version
  ```
- **Git**, **pip** y el módulo **venv** de Python.

Instala lo que falte con:

```bash
sudo apt update
sudo apt install -y git python3 python3-pip python3-venv
```

> Si `python3 --version` muestra una versión menor a 3.12, instala Python 3.12 desde el PPA deadsnakes:
> ```bash
> sudo add-apt-repository ppa:deadsnakes/ppa
> sudo apt update
> sudo apt install -y python3.12 python3.12-venv
> ```
> Y usa `python3.12` en lugar de `python3` en los comandos de abajo.

## 2. Descargar el proyecto

El repositorio es público, no pide usuario ni contraseña:

```bash
git clone https://github.com/WilverAFS/cafeteria-ito-ags.git
cd cafeteria-ito-ags
```

## 3. Crear el entorno virtual e instalar dependencias

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Esto instala tres paquetes: `numpy`, `matplotlib` y `pytest`.

> Si `python3 -m venv .venv` falla con un error de `ensurepip`, falta el paquete `python3-venv` (o `python3.12-venv`): instálalo con `apt` y repite el comando.

El entorno se activa cada vez que abras una terminal nueva para trabajar en el proyecto:

```bash
cd cafeteria-ito-ags
source .venv/bin/activate
```

Para salir del entorno: `deactivate`.

## 4. Comprobar que todo funciona

```bash
PYTHONPATH=. pytest -q
```

Debe terminar con `52 passed`. Si alguna prueba falla, revisa que estés en la rama `main` y con el entorno activado.

> Los tests importan los módulos del proyecto (`config`, `geometry`, ...), así que pytest necesita la raíz del proyecto en su ruta. `PYTHONPATH=.` hace eso. Sin él, la recolección falla con `ModuleNotFoundError: No module named 'config'`. (Desde el arreglo de esta noche, el archivo `tests/__init__.py` también permite correr `pytest -q` directo, pero la forma con `PYTHONPATH=.` funciona siempre.)

## 5. Ejecutar una optimización

```bash
python main.py optimize --seed 7
```

Qué hace: corre el algoritmo genético con una semilla fija (mismo resultado cada vez que repitas el comando) y genera:

- `outputs/mejor_solucion.png` — plano final con mesas, sillas, fila y pasillos, más la gráfica de evolución.
- `outputs/metricas.json` — sillas, mesas, aptitud, generaciones, semilla y tiempo.

En pantalla verás algo así:

```
Filas válidas disponibles: 4
Resultado válido: True
Sillas utilizables: 13
Mesas activas: 7
Aptitud: (13, -7)
Generaciones: 4; mejor: 1
Semilla: 7; tiempo: 7.446 s
```

Para ver la imagen:

```bash
xdg-open outputs/mejor_solucion.png
```

Para ver las métricas:

```bash
cat outputs/metricas.json
```

### Opciones del comando `optimize`

| Opción | Qué hace | Valor por defecto |
|---|---|---|
| `--seed` | Semilla (repite el mismo resultado) | `0` |
| `--population` | Tamaño de la población | `30` |
| `--generations` | Generaciones máximas | `20` |
| `--stagnation` | Generaciones sin mejora antes de parar | `3` |
| `--queue-index` | Cuál de las 4 filas válidas usar (0 a 3) | `0` |
| `--output` | Dónde guardar la imagen | `outputs/mejor_solucion.png` |
| `--metrics` | Dónde guardar las métricas | `outputs/metricas.json` |
| `--show` | Muestra la imagen en ventana al terminar | apagado |

Ejemplo con más generaciones:

```bash
python main.py optimize --seed 7 --generations 50 --stagnation 10
```

## 6. Ejecutar experimentos con varias semillas

```bash
python main.py experiment --runs 5 --seed-start 10
```

Corre el algoritmo 5 veces con las semillas 10, 11, 12, 13 y 14, y genera:

- `outputs/experimentos.csv` — una fila por ejecución.
- `outputs/experimentos.json` — resumen (mejor, promedio, tiempos) y detalle por ejecución.
- `outputs/mejor_experimento.png` — plano de la mejor ejecución.

### Opciones del comando `experiment`

| Opción | Qué hace | Valor por defecto |
|---|---|---|
| `--runs` | Cuántas ejecuciones | `5` |
| `--seed-start` | Primera semilla | `0` |
| `--population`, `--generations`, `--stagnation`, `--queue-index` | Igual que en `optimize` | los mismos |
| `--csv` | Dónde guardar la tabla | `outputs/experimentos.csv` |
| `--json` | Dónde guardar el resumen | `outputs/experimentos.json` |
| `--output` | Imagen de la mejor ejecución | `outputs/mejor_experimento.png` |

## 7. Cambiar las medidas del plano

Todas las medidas están en `config.py` (dimensiones de la cafetería, mesas, sillas, pasillos, coordenadas de obstáculos, puertas y fila). Edítalo con cualquier editor de texto; no hay que tocar la lógica del programa.

> Las medidas actuales son aproximadas. Cuando tengas las medidas reales de la cafetería, actualízalas ahí.

## 8. Problemas comunes

- **`python3: No module named venv`** — falta `python3-venv` (o `python3.12-venv`). Instálalo con `apt`.
- **`pip: command not found`** — falta `python3-pip`. Instálalo con `apt`.
- **`No se encontró una configuración válida para la fila`** — las coordenadas de `config.py` no dejan espacio para la fila. Revisa los cambios que hiciste en el plano.
- **La ventana de la imagen no se abre con `--show`** — necesitas sesión gráfica. Sin `--show` la imagen se guarda igual en `outputs/`.
- **La carpeta `outputs/` no se sube a Git** — es intencional, está en `.gitignore`. Los archivos generados son locales.

## Resumen rápido

```bash
sudo apt install -y git python3 python3-pip python3-venv
git clone https://github.com/WilverAFS/cafeteria-ito-ags.git
cd cafeteria-ito-ags
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
PYTHONPATH=. pytest -q
python main.py optimize --seed 7
python main.py experiment --runs 5 --seed-start 10
```
