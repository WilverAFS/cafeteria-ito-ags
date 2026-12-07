# Optimización de la cafetería del ITO mediante AGS

Programa en Python para optimizar la distribución de mesas y sillas en la cafetería del Instituto Tecnológico de Oaxaca mediante un Algoritmo Genético Simple personalizado.

## Estado del desarrollo

La **Etapa 1** implementa:

- Configuración centralizada en centímetros.
- Conversión conservadora a una cuadrícula de 10 cm.
- Cafetería aproximada de 10 x 9 m, representada por 90 x 100 celdas (90 de ancho por 100 de largo).
- Cocina, baños, platos sucios, mostrador, entrega y ocho pilares.
- Puertas exteriores e interiores con áreas de seguridad.
- Pasillo principal fijo entre las puertas exteriores y ramal hacia la fila.
- Validación de límites y continuidad de segmentos del pasillo.
- Visualización preliminar del plano sin mesas.
- Pruebas automatizadas con pytest.

Las coordenadas son aproximadas y pueden modificarse en `config.py` cuando se obtengan mediciones reales.

## Instalación

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

En Windows PowerShell, la activación del entorno es:

```powershell
.venv\Scripts\Activate.ps1
```

## Ejecutar pruebas

```bash
pytest
```

## Generar el plano preliminar

```bash
python main.py --output outputs/plano_etapa_1.png
```

Para abrir también una ventana de Matplotlib:

```bash
python main.py --show
```

## Estructura relevante

- `config.py`: dimensiones y coordenadas aproximadas.
- `geometry/layout.py`: construcción y validación del plano.
- `geometry/grid.py`: matriz de regiones identificables.
- `models/`: rectángulos, obstáculos, puertas y pasillos.
- `visualization/plot_layout.py`: plano preliminar.
- `tests/`: pruebas de la Etapa 1.

Consulta `EspecificacionesProyectoAGS.md` para las especificaciones completas.
