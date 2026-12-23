# 🔐 Password Security Toolkit 2.0

**Elaborado por Ing. Giovanni Ospina Osorio**  
Proyecto: [giovospo/password-security-toolkit](https://<scrubbed-url-domain>/giovospo/password-security-toolkit)

Aplicación educativa de escritorio en Python y Tkinter para evaluar requisitos básicos de contraseñas, detectar algunos patrones débiles y generar contraseñas aleatorias localmente.

## Características

- Interfaz azul oscuro y verde con indicador visual de puntuación.
- Cinco criterios: al menos 16 caracteres, mayúsculas, minúsculas, números y símbolos.
- Avisos sobre algunas contraseñas comunes, repeticiones, secuencias y años.
- Cota teórica de bits basada en el tamaño del alfabeto: **no representa entropía real ni garantiza seguridad**.
- Generador con `secrets`: de 16 a 128 caracteres y de 1 a 20 contraseñas, con los cinco criterios garantizados.
- Copia al portapapeles con intento de limpieza a los 30 segundos mientras la aplicación esté abierta y el contenido siga siendo el mismo.
- Menú de consola, pruebas `pytest` y automatización con GitHub Actions.
- Firma visible en la esquina inferior derecha: **Elaborado por Ing. Giovanni Ospina Osorio**.

## Instalación en Windows

### Instalador (cuando esté validado y publicado)

1. Descarga `PasswordSecurityToolkit-Setup-v2.0.0.exe` desde la versión oficial en GitHub Releases.
2. Ejecútalo y sigue el asistente de instalación.
3. Si lo deseas, selecciona el acceso directo del escritorio.
4. Abre **Password Security Toolkit** desde el menú Inicio.

El instalador está preparado para instalarse en la cuenta del usuario actual, sin solicitar privilegios de administrador. **Todavía debe validarse antes de distribuirlo**. No está firmado digitalmente.

### Ejecutable portable

Descarga `PasswordSecurityToolkit.exe` desde los artefactos de compilación o una futura versión oficial y ejecútalo sin instalar Python.

### Desde el código fuente

Requiere Python 3.10 o posterior con Tkinter:

```powershell
python -m tkinter
python gui.py
```

Para ejecutar el menú de consola:

```powershell
python main.py
```

## Pruebas

```powershell
python -m pip install pytest
python -m pytest -q
```

## Compilar el ejecutable localmente

```powershell
python -m pip install pyinstaller
python -m PyInstaller --noconfirm --clean --onefile --windowed --name PasswordSecurityToolkit gui.py
```

El ejecutable se generará en `dist/PasswordSecurityToolkit.exe`.

## Crear el instalador en GitHub Actions

1. Abre la pestaña [Actions](https://<scrubbed-url-domain>/giovospo/password-security-toolkit/actions).
2. Selecciona **Crear instalador Windows**.
3. Pulsa **Run workflow** en la rama `main`.
4. Si termina en verde, descarga el artefacto `PasswordSecurityToolkit-Installer-v2.0.0`.
5. Extrae el ZIP, instala y prueba antes de distribuirlo.

El instalador utiliza Inno Setup y su script se encuentra en `installer/PasswordSecurityToolkit.iss`. La compilación genera un artefacto, **no publica automáticamente una versión**. Para compilar un instalador localmente se necesita Inno Setup y el ejecutable creado previamente.

## Archivos principales

| Archivo | Función |
| --- | --- |
| `main.py` | Generación de contraseñas y menú de consola. |
| `security.py` | Evaluación adicional de patrones. |
| `gui.py` | Interfaz gráfica. |
| `test_main.py`, `test_security.py` | Pruebas automatizadas. |
| `.github/workflows/tests.yml` | Pruebas con GitHub Actions. |
| `.github/workflows/build-windows.yml` | Ejecutable portable Windows. |
| `.github/workflows/build-installer.yml` | Instalador Windows. |
| `installer/PasswordSecurityToolkit.iss` | Configuración de Inno Setup. |
| `RELEASE_NOTES_v2.0.0.md` | Notas de la versión preparadas para publicar. |

## Privacidad y limitaciones

- El análisis y la generación funcionan localmente; no envían contraseñas a servicios externos.
- No se verifican contraseñas filtradas ni todos los patrones débiles.
- Una puntuación de 5/5 no garantiza una contraseña segura.
- No introduzcas contraseñas reales durante demostraciones ni las compartas en capturas.
- El portapapeles puede ser leído por otras aplicaciones y su limpieza automática depende de que la aplicación siga abierta.
- Utiliza contraseñas únicas, un gestor de contraseñas y autenticación multifactor.

## Autoría

**Elaborado por Ing. Giovanni Ospina Osorio**  
GitHub: [@giovospo](https://<scrubbed-url-domain>/giovospo)

## Estado de publicación

**v2.0.0 en preparación.** Antes de crear la versión pública, comprobar pruebas, compilación, instalación, desinstalación y funcionamiento del ejecutable.
