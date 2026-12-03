# Metodología SDD portable

## Propósito

Convertir una petición en trabajo revisable, acotado y verificable. La profundidad del proceso debe corresponder al riesgo, tamaño e incertidumbre del cambio.

## Flujo

```mermaid
flowchart TD
    A[Petición] --> B[Aclarar objetivo, usuarios y límites]
    B --> C[Especificar requisitos y criterios]
    C --> D{¿Spec aprobada?}
    D -- No: revisar --> C
    D -- Sí --> E[Planificar solución y verificaciones]
    E --> F{¿Plan aprobado?}
    F -- No: revisar --> E
    F -- Sí --> G[Desglosar tareas y dependencias]
    G --> H{¿Ejecución autorizada?}
    H -- No --> I[Esperar gate configurado]
    I --> H
    H -- Sí --> J[Implementar dentro del alcance]
    J --> K{¿Cambió el alcance?}
    K -- Sí --> C
    K -- No --> L[Ejecutar verificaciones]
    L --> M{¿Pasan los criterios?}
    M -- No --> J
    M -- Sí --> N[Registrar evidencia, actualizar docs y cerrar]
```

1. **Aclarar:** identificar objetivo, usuarios, restricciones, supuestos y preguntas abiertas. Separar hechos de hipótesis.
2. **Especificar:** describir qué resultado se necesita, criterios comprobables y límites. Evitar elegir tecnología antes de entender los requisitos.
3. **Planificar:** explicar cómo cumplir la spec, alternativas relevantes, dependencias, riesgos y verificaciones.
4. **Desglosar:** crear tareas pequeñas con criterios de aceptación, archivos/componentes previstos, dependencias y evidencia de cierre.
5. **Autorizar:** usar el gate configurado por el proyecto. Puede requerir aprobación humana, issue en estado listo u otra señal explícita. Una checklist por sí sola no concede autorización.
6. **Implementar:** respetar el alcance aprobado. Si cambian los requisitos, actualizar spec/plan y obtener la aprobación que corresponda antes de ampliar el trabajo.
7. **Verificar y cerrar:** ejecutar las comprobaciones acordadas, registrar resultados y pendientes, actualizar documentación afectada y cerrar el tracker según sus reglas.

## Reglas de trabajo

- Una tarea entrega un resultado observable y tiene una forma concreta de verificarlo.
- Registrar dependencias y propiedad de archivos/componentes antes de paralelizar. No editar simultáneamente el mismo estado compartido.
- Mantener una fuente canónica para cada decisión. El tracker puede gobernar estado y responsables; los documentos conservan requisitos y evidencia.
- Los agentes de exploración y revisión son de solo lectura cuando así lo establezca el proyecto. Quien coordina sigue siendo responsable de integrar resultados.
- No inferir aprobación, acceso, disponibilidad de herramientas ni uso real a partir de una recomendación.
- No ejecutar acciones externas, irreversibles o con coste sin autorización suficiente del usuario y del proyecto.
- No ocultar incertidumbres, fallos de verificación ni trabajo pendiente.

## Adaptar los gates

Cada proyecto debe registrar en su constitución o configuración local:

- qué cambios requieren spec completa, mini-spec o vía rápida;
- quién aprueba spec, plan, tareas y cambios de alcance;
- qué tracker usa, si alguno, y cuál es la fuente de verdad de estado/asignación;
- cómo se autorizan ramas, commits, revisiones, merges y publicaciones;
- qué verificaciones y umbrales aplican a cada tipo de cambio;
- qué acciones requieren una aprobación adicional y qué acciones están prohibidas.

Los ejemplos de este kit no sustituyen políticas existentes ni conceden permisos. Si hay conflicto, resolverlo con la persona responsable antes de ejecutar el cambio.

## Definición de terminado

Una tarea está terminada cuando cumple sus criterios de aceptación, pasa las verificaciones requeridas, registra evidencia y pendientes, y actualiza la documentación afectada. No marcar una casilla como completada sin evidencia.
