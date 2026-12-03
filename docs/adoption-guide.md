# Adopción en otros proyectos y equipos

## Instalar desde GitHub

El repositorio es público. Con Git instalado, clona el kit y ejecuta el inicializador sobre una carpeta de proyecto que ya exista.

Linux/macOS:

```bash
git clone https://github.com/RiverFlow96/sdd-workflow-kit.git
cd sdd-workflow-kit
python3 scripts/init.py /ruta/al/repositorio
```

Windows PowerShell:

```powershell
git clone https://github.com/RiverFlow96/sdd-workflow-kit.git
cd sdd-workflow-kit
py scripts/init.py "C:\ruta\al\repositorio"
```

También puedes descargar el ZIP del repositorio. Una vez copiado el kit a la máquina, el inicializador no necesita conexión de red.

## Configurar el proyecto destino

1. Revisa los archivos creados y completa `docs/sdd/project-policy.md` con las reglas aprobadas del proyecto.
2. Lee `docs/sdd/methodology.md` y adapta los gates al tamaño y riesgo del trabajo.
3. Usa las plantillas de `docs/sdd/templates/` para cada cambio.
4. Si `AGENTS.md` o `CLAUDE.md` ya existían, el inicializador los conserva. Integra las instrucciones manualmente y revisa conflictos antes de usar agentes.
5. Versiona los archivos del proyecto destino según su flujo normal. SDD Workflow Kit no crea commits ni Issues.

## Actualizar una instalación

La inicialización no sobrescribe archivos. Para actualizar una instalación, compara los archivos del proyecto con la nueva versión del kit, aplica los cambios de forma revisable y conserva las decisiones locales. No copies a ciegas sobre documentos modificados.

## Variaciones por agente

Usa los archivos que el host descubre de forma nativa solo después de consultar su documentación vigente. Si un host necesita instrucciones separadas, haz que apunten a la metodología y política locales. Evita enlaces simbólicos como mecanismo obligatorio: no todos los sistemas, empaquetadores o clones los preservan de la misma forma.
