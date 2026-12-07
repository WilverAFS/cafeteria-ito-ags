# Optimización de la cafetería del ITO mediante AGS

Programa en Python para optimizar la distribución de mesas y sillas en la cafetería del Instituto Tecnológico de Oaxaca mediante un Algoritmo Genético Simple personalizado.

## Estado del desarrollo

### Etapa 1

- Configuración centralizada y cuadrícula de 10 cm.
- Plano aproximado de 90 x 100 celdas (90 de ancho por 100 de largo).
- Obstáculos, puertas, áreas de seguridad y pasillo principal fijo.
- Visualización preliminar del plano.

### Etapa 2

- Mesas cuadradas configurables de 90 cm por lado.
- Detección de superposiciones y colisiones con regiones reservadas.
- Agrupación de mesas únicamente por lados completos.
- Detección de lados ocupados entre mesas unidas.
- Generación automática de hasta cuatro sillas por mesa.
- Sillas físicas de 50 x 50 cm y profundidad funcional de 90 cm.
- Rechazo de sillas fuera de límites o en conflicto con obstáculos, puertas, pasillo principal, mesas y áreas reservadas.
- Selección determinista sin superposición entre rectángulos funcionales.
- Detección de mesas sin sillas utilizables.

Las coordenadas y dimensiones siguen siendo aproximadas y pueden modificarse en `config.py`.

## Instalación

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

En Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

## Pruebas

```bash
pytest -q
```

## Generar el plano base

```bash
python main.py --output outputs/plano_etapa_1.png
```

Los módulos `geometry/furniture.py`, `models/table.py` y `models/chair.py` pueden utilizarse para evaluar distribuciones de prueba antes de integrar el AGS.

Consulta `EspecificacionesProyectoAGS.md` para las especificaciones completas.
