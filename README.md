# 🔐 Password Security Toolkit 2.0

Aplicación educativa de escritorio para evaluar criterios de contraseñas, detectar algunos patrones débiles y generar contraseñas aleatorias de forma local. Desarrollada en Python con Tkinter.

**Elaborado por Ing. Giovanni Ospina Osorio**

## Funcionalidades

- Interfaz oscura azul y verde con indicador de puntuación y barra de progreso.
- Comprobación de cinco criterios: longitud mínima de 16, mayúsculas, minúsculas, números y símbolos.
- Avisos de algunas contraseñas comunes, repeticiones, secuencias y años reconocibles.
- Estimación de **cota teórica máxima** de bits basada en el alfabeto. **No es entropía real ni una garantía de seguridad.**
- Generación criptográficamente aleatoria con `secrets`: de 16 a 128 caracteres, hasta 20 contraseñas, garantizando los cinco criterios.
- Copia al portapapeles y limpieza tras 30 segundos mientras la aplicación esté abierta y el contenido no haya cambiado.
- Versión de consola, pruebas `pytest` y automatización con GitHub Actions.

## Ejecutar en Windows

Requiere Python 3.10 o posterior con Tkinter.

```powershell
python -m tkinter
python gui.py
```

Versión de consola:

```powershell
python main.py
```

Pruebas:

```powershell
python -m pip install pytest
python -m pytest -q
```

## Crear un ejecutable .exe en tu ordenador

PyInstaller empaqueta Python y sus dependencias. Para construir un ejecutable de Windows debes hacerlo en Windows.

```powershell
python -m pip install pyinstaller
python -m PyInstaller --noconfirm --clean --onefile --windowed --name PasswordSecurityToolkit gui.py
```

El resultado estará en `dist/PasswordSecurityToolkit.exe`. Compruébalo en tu ordenador antes de distribuirlo.

## Generar el ejecutable en GitHub Actions

1. Abre la pestaña **Actions** del repositorio.
2. Selecciona **Construir ejecutable Windows**.
3. Pulsa **Run workflow** y selecciona `main`.
4. Cuando finalice correctamente, abre la ejecución y descarga el artefacto **PasswordSecurityToolkit-Windows**.
5. Extrae el ZIP para obtener el `.exe`.

Este flujo crea un **artefacto de Actions**, no publica automáticamente una versión en GitHub Releases.

## Archivos

- `main.py`: funciones de generación y consola.
- `security.py`: análisis adicional de patrones.
- `gui.py`: interfaz Tkinter.
- `test_main.py` y `test_security.py`: pruebas.
- `.github/workflows/tests.yml`: pruebas automáticas.
- `.github/workflows/build-windows.yml`: compilación manual o al crear una etiqueta `v*`.

## Seguridad y límites

No introduzcas contraseñas reales durante demostraciones. La aplicación no envía contraseñas a Internet ni las guarda en archivos. El portapapeles puede ser leído por otras aplicaciones y su limpieza automática solo funciona mientras esta ventana siga abierta. Los patrones detectados no constituyen un análisis exhaustivo. Utiliza contraseñas únicas y un gestor de contraseñas.

## Autoría

**Elaborado por Ing. Giovanni Ospina Osorio**  
GitHub: [@giovospo](https://<scrubbed-url-domain>/giovospo)
