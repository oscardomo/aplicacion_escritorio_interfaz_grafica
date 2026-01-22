# Editor de Notas

Una aplicación de escritorio para editar y gestionar notas de texto, desarrollada en Python con una interfaz gráfica moderna usando Tkinter.

## Características

- 📝 **Editor de texto completo** con numeración de líneas automática
- 💾 **Gestión de archivos**: Abrir, guardar y guardar como
- ✏️ **Herramientas de edición**: Deshacer, rehacer, cortar, copiar y pegar
- 🔤 **Personalización de fuente**: Cambiar tipo, tamaño y estilo
- 🌈 **Temas visuales**: Modo claro y oscuro
- 🔍 **Búsqueda y reemplazo** de texto
- ⌨️ **Atajos de teclado** para operaciones rápidas
- 💾 **Guardado automático** de configuración
- 🛠️ **Herramientas avanzadas**: Integración con API (preparada)

## Requisitos

- Python 3.7 o superior
- Tkinter (incluido por defecto en la mayoría de instalaciones de Python)

## Instalación

1. Clona o descarga el repositorio
2. Asegúrate de tener Python instalado
3. No se requieren dependencias externas (Tkinter viene integrado)

## Uso

Para ejecutar la aplicación:

```bash
python notas.py
```

## Atajos de teclado

| Atajo | Acción |
|-------|--------|
| Ctrl+O | Abrir archivo |
| Ctrl+S | Guardar archivo |
| Ctrl+Q | Salir |
| Ctrl+Z | Deshacer |
| Ctrl+Y | Rehacer |
| Ctrl+X | Cortar |
| Ctrl+C | Copiar |
| Ctrl+V | Pegar |
| Ctrl+H | Buscar y reemplazar |

## Estructura del Proyecto

```
aplicacion_escritorio_interfaz_grafica/
└── notas.py          # Archivo principal de la aplicación
```

## Características principales

### Editor de Texto
- Área de edición amplia y responsiva
- Números de línea sincronizados automáticamente
- Soporte para deshacer/rehacer

### Gestión de Archivos
- Abrir archivos de texto existentes
- Crear nuevos archivos
- Guardar cambios con notificación de cambios pendientes
- Detecta automáticamente si hay cambios sin guardar

### Personalización
- Cambiar tipo de fuente
- Ajustar tamaño de fuente
- Seleccionar entre diferentes estilos
- Guardar preferencias automáticamente

## Configuración

La aplicación guarda automáticamente tu configuración (fuente, tamaño, estilo) en un archivo JSON local. Esta información se carga cada vez que inicias la aplicación.

## Desarrollo

Este proyecto es una aplicación de escritorio simple y eficiente. El código está estructurado de manera modular con métodos para cada funcionalidad principal.

## Licencia

Este proyecto es de código abierto y disponible para uso personal y educativo.

## Contribuciones

Las contribuciones son bienvenidas. Por favor, siéntete libre de:
- Reportar bugs
- Sugerir nuevas características
- Mejorar la documentación

---

**Versión**: 1.0  
**Última actualización**: Enero 2026
