# ESTADO de tare (actualizado el 22/12/2026, 09:20)

## Terminado (primera versión completa para revisar)
- **Concepto y nombre:** ver LEEME.md. Los textos para Behance (ES/EN, con el porqué del logo) están en `05_behance/textos-behance.md`.
- **Logo:** `01_identidad/logo/` (`08_scripts/logo.py`).
- **Instagram:** `01_identidad/instagram/` con 9 posts y la grilla (`08_scripts/instagram.py`).
- **App:** `02_app/app-v2.html` (vigente) con 10 pantallas exportadas a `02_app/pantallas/`, más la secuencia `reveal/` y su versión `reveal240/`.
- **Blender:** `03_mockups/tare-mockups-v1.blend`.
  - Escenas: `tare` (mockups), `motion_logo` (LINK_COPY de `tare`, comparten objetos) y `motion_app`.
  - Módulo `08_scripts/tare_bl.py`.
  - Renders en `03_mockups/render/`: 00-portada, 01-heroe-v2, 02-trio-cenital-v2, 03-escultura-oscuro-v2, 04-icono-3d-v3, 05-fila-pantallas-v2 y 06-bloqueo-v2.
- **Motion:**
  - `04_motion/tare-logo-motion-v1.mp4` (7,5 s, del 3D al lockup 2D, con música y efectos).
  - `04_motion/tare-app-reveal-v1.mp4` (8 s, el número pasa de $4.920,18 a $1.284,50).
  - `04_motion/tare-reel-v1.mp4` (los dos con un fundido, para Behance).
  - **After Effects editable:** `04_motion/ae/tare-logo-2d.aep`, todo con capas de forma (lo genera `08_scripts/after/tare_ae_logo.jsx`, que sale de `ae_logo_gen.py`). Render: `tare-logo-2d-ae.mp4`.
  - Música: Pixabay 398329 (tomada de `onda/07_audio/musica`). Efectos de `onda/07_audio/efectos`.
- **Behance:**
  - `05_behance/`: 12 editoriales de 1920 de ancho (HTML, PNG @2x y PDF), con la portada nueva y la editorial de motion (10b).
  - En la PC, la portada vigente es `tare-01-portada-v2.*` (la v1 tenía el logo encima del celular).
- Las dos versiones del manual: `tare-manual-de-marca-v2.pdf` (vigente) y v1.
  - Orden sugerido: 01 portada, 02 concepto, 03 logo, 04 color y tipografía, 05 interfaz, 06 héroe, 07 trío, 08 fila, 09 ícono, 10 bloqueo, 10b motion + reel incrustado, 11 cierre.

## Notas técnicas
- **After Effects:**
  - El puente MCP no levantó: Window > Extensions > AE MCP Bridge aparecía deshabilitado.
  - El script se corrió con `AfterFX.exe -r script.jsx` (lanzado desde el Python de Blender).
  - Renderizar desde la interfaz colgó AE: usar **aerender** (`aerender.exe -project x.aep`).
- **Blender:** renders largos en segundo plano con `subprocess.Popen([bpy.app.binary_path,'-b',archivo,'-S',escena,'-a'])`.

## Posibles próximos pasos (si Juan quiere)
- Ajustes según lo que opine Juan: nombre, color de acento, textos.
- Más tomas: una mano sosteniendo el celular, o una tarjeta física.
- Web de tare, como la de onda.
- Subir el borrador a Behance. NO publicar sin que Juan lo pida.
