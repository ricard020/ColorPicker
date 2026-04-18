# Color Picker | Extractor de Colores de Pantalla

<img src="assets/logo/logo-png.png" width="200" alt="Color Picker Logo">

![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Platform](https://img.shields.io/badge/platform-Windows-lightgrey.svg)

Color Picker es una herramienta de productividad que permite capturar codigos de color HEX desde cualquier pixel de tu pantalla, con soporte para bandeja del sistema y atajos de teclado globales.

## Vista Previa

![Captura de pantalla](assets/images/screenshot.png)

## Caracteristicas Principales

- **Precision Total:** Selector de color con lupa integrada para capturar el pixel exacto.
- **Flujo de Trabajo Rapido:** Copia el codigo HEX al portapapeles de forma automatica al seleccionar.
- **Acceso en Segundo Plano:** Minimizado a la bandeja del sistema (System Tray) para uso constante.
- **Hotkeys Personalizadas:**
  - `Ctrl + Espacio`: Mostrar/Ocultar aplicacion.
  - `Espacio`: Capturar color seleccionado.
  - `Esc`: Cancelar seleccion.

## Requisitos

- Python 3.8 o superior.
- Librerias listadas en `requirements.txt`.

## Instalacion

1. Clona el repositorio o descarga los archivos.
2. Abre una terminal en la carpeta del proyecto.
3. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

## Uso

1. Ejecuta la aplicacion:
   ```bash
   python main.py
   ```
2. Activa el selector desde la interfaz o con el atajo de teclado.
3. Posiciona el mouse sobre el color deseado y presiona `Espacio`.
4. El codigo HEX se copiara inmediatamente a tu portapapeles.

## Estructura del Proyecto

```text
Extraer color/
├── main.py                    # Punto de entrada
├── requirements.txt           # Dependencias (Pillow, pyautogui, etc.)
├── assets/                    # Recursos visuales e iconos
├── src/                       # Codigo fuente
│   ├── app.py                 # Controlador principal
│   ├── ui/                    # Definicion de la interfaz
│   └── utils/                 # Helpers de sistema
```

## Tecnologias Utilizadas

- [Python](https://www.python.org/)
- [Tkinter](https://docs.python.org/3/library/tkinter.html) - GUI
- [Pillow](https://python-pillow.org/) - Manejo de imagenes
- [PyAutoGUI](https://pyautogui.readthedocs.io/) - Captura de coordenadas
- [Pystray](https://github.com/moses-palmer/pystray) - Icono en bandeja de sistema

## Licencia

Este proyecto es de uso libre para propositos educativos y personales.

## Autor

- **Ricardo** - [GitHub](https://github.com/[tu-usuario])
