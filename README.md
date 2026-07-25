# Sistema de reconocimiento facial para hogares inteligentes

Proyecto de demostración de reconocimiento facial que activa acciones simuladas en un hogar inteligente según la persona detectada.

Características mínimas:
- Detecta y reconoce caras usando imágenes en `known_faces/`.
- Simula acciones del hogar (prints): música, iluminación, temperatura.
- Modo webcam o imagen de prueba.

Requisitos (ver `requirements.txt`):
- Python 3.8+
- OpenCV, face_recognition, numpy

Estructura:
- `src/` : código fuente
- `known_faces/` : coloque aquí imágenes de personas conocidas. Nombre de archivo: `Nombre_child.jpg` para niños, `Nombre.jpg` para adultos (el sufijo `_child` indica niño).

Uso rápido:
1. Crear y activar un entorno virtual:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

2. Añadir imágenes a `known_faces/` (ej. `Alice.jpg`, `Tom_child.jpg`).

3. Ejecutar con webcam:

```bash
python src/main.py --mode webcam
```

4. Ejecutar con imagen de prueba:

```bash
python src/main.py --mode image --image_path examples/test.jpg
```

Descargar imágenes de ejemplo:

1. Puedes proporcionar tus propias imágenes en `known_faces/` (ej. `Alice.jpg`, `Tom_child.jpg`).
2. O usar el script `examples/download_examples.py` para descargar imágenes públicas; el script pide URLs y guarda las imágenes en `known_faces/` y `examples/`.

Ejemplo para ejecutar el script:

```bash
python examples/download_examples.py
```

Después de añadir imágenes reales, ejecuta:

```bash
python src/main.py --mode image --image_path examples/test_Alice.jpg
```

Notas:
- Si no quieres instalar `face_recognition` (requiere compilación de dlib), puedes usar `--simulate` para ejecutar el flujo sin reconocimiento real.

Fallback por nombre (comportamiento cuando fallan las librerías pesadas)
---------------------------------------------------------------

Si `face_recognition` / `dlib` no pueden generar codificaciones (por ejemplo problemas
con el binario dlib), el proyecto ahora guarda los nombres de las imágenes de
`known_faces/` y realiza una coincidencia simple por nombre de archivo como
respaldo. Esto permite ejecutar y probar las acciones simuladas sin reconocimiento
facial binario operativo.

Convenciones para `known_faces/`:
- Nombre de adulto: `Nombre.jpg` → `Nombre` (ej. `Alice.jpg`)
- Nombre de niño: `Nombre_child.jpg` → `Nombre` + marcado como niño (ej. `Tom_child.jpg`)

Comandos rápidos para probar el fallback desde la consola:

Activar entorno (si usas conda `fr`):

```bash
conda activate fr
```

Modo simulate (no necesita librerías pesadas):

```bash
python src/main.py --mode simulate
```

Probar reconocimiento sobre una imagen (usará fallback por nombre si no hay encodings):

```bash
python src/main.py --mode image --image_path known_faces/Cesar_converted.jpg
```

Prueba inline: cargar `known_faces/` y mostrar el resultado del fallback por nombre:

```bash
python - <<'PY'
import sys
sys.path.insert(0,'src')
from face_recog import FaceRecognizer
rec = FaceRecognizer()
rec.load_known_faces('known_faces')
print('known_names =', rec.known_names)
print('recognize ->', rec.recognize_image('known_faces/Cesar_converted.jpg'))
PY
```