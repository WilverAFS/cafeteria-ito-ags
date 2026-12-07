# Optimización de la cafetería del ITO mediante AGS

Programa en Python para optimizar la distribución de mesas y sillas en la cafetería del Instituto Tecnológico de Oaxaca mediante un Algoritmo Genético Simple personalizado.

## Estado del desarrollo

### Etapa 1

Configuración, cuadrícula, obstáculos, puertas, áreas de seguridad, pasillo principal fijo y visualización preliminar.

### Etapa 2

Mesas cuadradas, agrupaciones por lados completos, sillas automáticas, rectángulos funcionales y validación de colisiones.

### Etapa 3

- Generación de trayectorias de fila con cuatro bloques de 1 x 1 m.
- Rechazo de ciclos cuadrados, bifurcaciones y bloques desconectados.
- Validación de que un extremo llegue al mostrador.
- Validación de conexión con el pasillo principal.
- Máscara de espacio físicamente transitable.
- Validación conservadora de pasillos secundarios de 70 cm mediante máscara de holgura.
- Búsqueda en anchura para conectar accesos de sillas con el pasillo principal.
- Detección de interrupciones del pasillo principal entre puertas exteriores.
- Infracciones explícitas para sillas sin acceso secundario.

Las dimensiones y coordenadas siguen siendo aproximadas y configurables.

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

## Plano base

```bash
python main.py --output outputs/plano_etapa_1.png
```

Consulta `EspecificacionesProyectoAGS.md` para las especificaciones completas.
