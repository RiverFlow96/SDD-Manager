<div align="center">

# SDD Workflow Kit

### Una metodología SDD portable para proyectos y agentes de código

Convierte ideas en especificaciones, planes y tareas verificables. Instálala en otros repositorios sin añadir dependencias ni modificar la configuración global de tus agentes.

[![Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-3776AB.svg)](https://www.python.org/)
![Markdown](https://img.shields.io/badge/docs-Markdown-333333.svg)

</div>

---

## Flujo SDD

```mermaid
flowchart TD
    A[Petición] --> B[Aclarar alcance]
    B --> C[Especificar requisitos]
    C --> D{¿Spec aprobada?}
    D -- No --> C
    D -- Sí --> E[Planificar]
    E --> F{¿Plan aprobado?}
    F -- No --> E
    F -- Sí --> G[Desglosar tareas]
    G --> H{¿Tarea autorizada?}
    H -- No --> I[Esperar aprobación]
    I --> H
    H -- Sí --> J[Implementar]
    J --> K{¿Verificación correcta?}
    K -- No --> J
    K -- Sí --> L[Registrar evidencia y cerrar]
```

SDD Workflow Kit aporta el método y los archivos iniciales. Cada equipo decide sus aprobaciones, tracker, comandos de verificación y reglas técnicas.

## Inicio rápido

Necesitas Git y Python 3.9 o superior. Clona el repositorio y apunta el inicializador a una carpeta de proyecto que ya exista:

```bash
git clone https://github.com/RiverFlow96/sdd-workflow-kit.git
cd sdd-workflow-kit
python3 scripts/init.py /ruta/a/tu-proyecto
```

En Windows, ejecuta desde PowerShell:

```powershell
git clone https://github.com/RiverFlow96/sdd-workflow-kit.git
cd sdd-workflow-kit
py scripts/init.py "C:\ruta\a\tu-proyecto"
```

El inicializador es local y autocontenido. No necesita conexión a internet una vez clonado el kit.

## Después de instalar

1. En el proyecto destino, completa `docs/sdd/project-policy.md` con responsables, gates, tracker y verificaciones.
2. Lee `docs/sdd/methodology.md` y adáptala a la escala y el riesgo del proyecto.
3. Crea cada cambio a partir de `docs/sdd/templates/spec.md`, `plan.md` y `tasks.md`.
4. Revisa las instrucciones de agentes y combina manualmente cualquier archivo que ya existía.

### Archivos que se crean

```text
tu-proyecto/
├── AGENTS.md                         # solo si no existía
├── CLAUDE.md                         # solo si no existía
└── docs/sdd/
    ├── methodology.md
    ├── project-policy.md             # completar antes de usar
    └── templates/
        ├── spec.md
        ├── plan.md
        └── tasks.md
```

Los archivos existentes se preservan: el inicializador nunca los sobrescribe. Si ya tienes `AGENTS.md` o `CLAUDE.md`, integra sus instrucciones con las plantillas manualmente.

## Qué incluye

| Ruta | Para qué sirve |
|---|---|
| [`docs/methodology.md`](docs/methodology.md) | Flujo SDD, reglas de trabajo y definición de terminado |
| [`docs/templates/`](docs/templates/) | Plantillas canónicas para spec, plan y tareas |
| [`templates/project/`](templates/project/) | Política local e instrucciones iniciales para agentes |
| [`adapters/`](adapters/README.md) | Cómo conectar otros agentes sin duplicar reglas |
| [`docs/adoption-guide.md`](docs/adoption-guide.md) | Instalación, actualización y adaptación a otros equipos |
| [`scripts/init.py`](scripts/init.py) | Inicializador seguro que conserva archivos preexistentes |

## Diseñado para adaptarse

- **Sin dependencia de tracker:** GitHub Issues, Jira, GitLab o ningún tracker; se configura por proyecto.
- **Sin configuración global:** no instala agentes, skills, paquetes ni servicios.
- **Instrucciones compartidas:** `AGENTS.md` y `CLAUDE.md` remiten al método y a la política local.
- **Portable:** Markdown y Python estándar; la copia instalada funciona sin depender de este repositorio.
- **Control humano:** el kit documenta gates; no crea tareas remotas, ramas, commits ni despliegues automáticamente.

> Las reglas de dominio, tecnología, seguridad y gobierno de cada proyecto deben configurarse localmente; no son predeterminados de este kit.

## Licencia

SDD Workflow Kit se ofrece bajo **Apache License 2.0**. Puedes consultar sus condiciones en [`LICENSE`](LICENSE) y el [texto oficial](https://www.apache.org/licenses/LICENSE-2.0).
