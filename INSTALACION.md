# IORegistryExplorer en castellano · Beta 1

Necesitas macOS, Python 3.8 o posterior y tu propia copia de **IORegistryExplorer 3.0.2 (14) de Apple**. El generador funciona sin conexión y no requiere permisos de administrador.

1. [Descarga el ZIP](https://github.com/kaoskinkae/IORegistryExplorer/releases/download/v3.0.2-beta1/IORegistryExplorer-3.0.2-beta1.zip) y descomprímelo. Mantén juntos `traducir.py` y `es.json`.
2. Abre Terminal. Escribe `python3` seguido de un espacio, arrastra `traducir.py` a la ventana y pulsa Intro. Si la aplicación está fuera de Aplicaciones, antes de pulsar Intro añade otro espacio y arrastra también la aplicación.
3. Cuando veas «Traducción lista», encontrarás la carpeta `es.lproj` junto al script. Cierra IORegistryExplorer y duplica la aplicación en el Finder con ⌘D. Conserva el original.
4. Haz clic derecho en **la copia** y elige **Mostrar contenido del paquete**. Abre `Contents/Resources` y pega ahí `es.lproj`, junto a `English.lproj`. Si ya existe una traducción, utiliza una copia limpia.
5. Abre la copia con macOS en español. Comprueba los menús **Archivo** y **Edición** y prueba **Buscar**.

## Si algo falla

- Si falta un recurso o es incompatible, comprueba la versión y conserva intactos los archivos en inglés. No fuerces la instalación.
- Si ya generaste la carpeta, puedes reutilizarla o descomprimir el ZIP en otra ubicación.
- Modificar el paquete puede invalidar su firma. Si macOS bloquea la copia, utiliza el original sin desactivar las protecciones.
- Para volver atrás, cierra la copia y abre el original. La traducción no corrige los [cierres observados en Tahoe](https://github.com/kaoskinkae/IORegistryExplorer-Info).

[Comunicar una errata](https://github.com/kaoskinkae/IORegistryExplorer/issues/new) indicando el menú, el texto actual y la corrección sugerida. Evita adjuntar datos personales, números de serie o volcados del registro.
