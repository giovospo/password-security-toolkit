# Password Security Toolkit

Herramienta educativa en Python para evaluar cinco criterios básicos de contraseñas y generar contraseñas aleatorias.

## Uso

Requiere Python 3.10 o superior. No requiere paquetes externos para ejecutar.

- Consola: `python main.py`
- Interfaz gráfica (si está disponible `gui.py`): `python gui.py`
- Pruebas: `python -m pip install pytest` y `python -m pytest -q`

## Funcionalidades

- Evaluación de longitud mínima de 16 caracteres, mayúsculas, minúsculas, números y símbolos.
- Generación de contraseñas de 16 a 128 caracteres, con los tipos de caracteres requeridos.
- Generación de hasta 20 contraseñas por operación.
- Recomendaciones básicas.

## Seguridad

La puntuación 0-5 es orientativa: no mide entropía real, patrones ni contraseñas filtradas. No compartas contraseñas reales ni las guardes en el repositorio. Si copias una contraseña al portapapeles, límpialo tras usarla.

## Automatización

GitHub Actions puede ejecutar `python -m pytest -q` en cada push y pull request mediante `.github/workflows/tests.yml`.

## Autor

Giovanni Ospina Osorio
