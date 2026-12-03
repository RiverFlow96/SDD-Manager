# Adaptadores de agente

Las instrucciones compartidas viven en `templates/project/AGENTS.md`; el flujo vive en `docs/methodology.md`. Los adaptadores deben apuntar a esas fuentes o incorporar una copia sincronizada, sin inventar gates ni permisos distintos.

## Codex y agentes compatibles con AGENTS.md

Instalar el archivo `AGENTS.md` en la raíz del repositorio destino. Ajustarlo solo para añadir instrucciones locales y conservar la referencia a `docs/sdd/methodology.md`.

## Claude Code

El kit instala `CLAUDE.md` como punto de entrada equivalente. Si el repositorio ya tiene uno, combinar manualmente las instrucciones en vez de sobrescribirlo. No instalar ni modificar configuración global.

## Otros agentes

Crear un archivo de entrada propio del host solo tras verificar su formato y precedencia en la documentación oficial vigente. Debe enlazar la metodología y las instrucciones del proyecto. El kit no asume que todos los hosts descubren el mismo nombre de archivo ni interpretan enlaces de la misma manera.

## Prevención de divergencia

Cuando se copien instrucciones en más de un archivo, mantener el mismo contenido normativo y verificar explícitamente las diferencias. Un enlace simbólico puede ser cómodo en una máquina y poco portable en otros sistemas, por lo que no es el mecanismo predeterminado.
