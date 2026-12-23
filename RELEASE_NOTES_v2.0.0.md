# Password Security Toolkit v2.0.0

**Elaborado por Ing. Giovanni Ospina Osorio**

## Novedades

- Nueva interfaz de escritorio Tkinter con tema azul oscuro y verde turquesa.
- Barra visual de puntuación y cinco criterios básicos de formato.
- Detección orientativa de contraseñas comunes, repeticiones, secuencias y años.
- Recomendaciones para mejorar contraseñas.
- Generación criptográficamente aleatoria de 1 a 20 contraseñas, de 16 a 128 caracteres, con mayúsculas, minúsculas, números y símbolos.
- Copia temporal al portapapeles, con intento de limpieza después de 30 segundos mientras la aplicación esté abierta y el contenido no cambie.
- Firma de autor en la esquina inferior derecha: «Elaborado por Ing. Giovanni Ospina Osorio».
- Pruebas automatizadas con pytest y GitHub Actions.
- Compilación de ejecutable Windows y preparación de instalador con Inno Setup.

## Instalación

**Opción A, instalador Windows (una vez validado y adjuntado):** descarga `PasswordSecurityToolkit-Setup-v2.0.0.exe`, ejecútalo y sigue el asistente. Se instalará para el usuario actual y podrás crear un acceso directo opcional en el escritorio.

**Opción B, versión portable:** descarga `PasswordSecurityToolkit.exe` y ejecútalo directamente.

**Opción C, código fuente:** ejecuta `python gui.py` con Python y Tkinter instalados.

## Limitaciones y seguridad

- El indicador de puntuación es orientativo: no garantiza la seguridad de una contraseña.
- La cota teórica de bits no equivale a entropía real.
- No se comprueban filtraciones ni todos los patrones previsibles.
- No introduzcas contraseñas reales durante demostraciones ni las compartas en capturas.
- El portapapeles puede ser accesible para otras aplicaciones. La limpieza automática no funciona si la aplicación se cierra antes.
- El instalador no está firmado digitalmente; Windows podría mostrar advertencias de reputación. Verifica el origen antes de ejecutarlo.

## Antes de publicar

- [ ] Confirmar que las pruebas de GitHub Actions están en verde.
- [ ] Compilar y descargar el instalador desde Actions.
- [ ] Instalar, abrir y desinstalar en un equipo Windows de prueba.
- [ ] Probar Evaluar, Generar, Copiar y la firma de autor.
- [ ] Adjuntar el instalador validado a la versión `v2.0.0` en GitHub Releases.

Estas notas están **preparadas para publicación**, pero la versión no se publica automáticamente.
