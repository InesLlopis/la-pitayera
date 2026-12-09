# Especificaciones de La Pitayera

## 1. Objetivo

Este directorio contiene las especificaciones funcionales de cuatro funcionalidades del proyecto La Pitayera, elaboradas utilizando dos herramientas de desarrollo guiado por especificaciones (*Spec-Driven Development*): OpenSpec y GitHub Spec Kit.

El objetivo de la práctica es documentar funcionalidades existentes del proyecto, analizar sus requisitos y criterios de aceptación y comparar el proceso de trabajo de ambas herramientas.

Las especificaciones se basan en el código existente. No se han implementado nuevas funcionalidades ni se han modificado los modelos, formularios, vistas o plantillas de la aplicación.

## 2. Estructura del directorio

```text
specs/
├── README.md
├── openspec/
│   ├── catalogo-productos/
│   │   ├── proposal.md
│   │   ├── spec.md
│   │   ├── design.md
│   │   └── tasks.md
│   └── gestion-inventario/
│       ├── proposal.md
│       ├── spec.md
│       ├── design.md
│       └── tasks.md
└── speckit/
    ├── gestion-pedidos/
    │   ├── spec.md
    │   ├── plan.md
    │   ├── research.md
    │   ├── data-model.md
    │   ├── quickstart.md
    │   ├── tasks.md
    │   ├── contracts/
    │   └── checklists/
    └── facturacion-cobros/
        ├── spec.md
        ├── plan.md
        ├── research.md
        ├── data-model.md
        ├── quickstart.md
        ├── tasks.md
        ├── contracts/
        └── checklists/
```
**Nota sobre la estructura:** Se han conservado también los directorios originales generados por las herramientas (`openspec/` y `specs/001-gestion-pedidos/`, `specs/002-facturacion-cobros/`). Las carpetas `specs/openspec/` y `specs/speckit/` contienen copias organizadas de los documentos para facilitar su consulta y presentación en esta entrega.

## 3. Especificaciones realizadas

### 3.1. OpenSpec

Se han documentado dos funcionalidades:

**Catálogo de productos y categorías**
- Gestión de productos y categorías.
- Relaciones entre ambas entidades.
- Requisitos y criterios de aceptación.
- Propuesta, diseño y tareas del cambio.

**Gestión de inventario**
- Gestión de movimientos de inventario.
- Tipos de movimiento y relaciones existentes.
- Requisitos y criterios de aceptación.
- Propuesta, diseño y tareas del cambio.

Cada funcionalidad contiene los documentos generados durante el flujo de OpenSpec: `proposal.md`, `spec.md`, `design.md` y `tasks.md`.

Los dos cambios se han archivado una vez completada su documentación.

### 3.2. GitHub Spec Kit

Se han documentado otras dos funcionalidades:

**Gestión de pedidos y detalles**
- Registro, consulta, actualización y eliminación de pedidos.
- Gestión de detalles asociados a pedidos y productos.
- Restricciones de unicidad y protección de relaciones.
- Validaciones y escenarios de aceptación.

**Gestión de facturas y cobros**
- Registro y mantenimiento de facturas.
- Registro y mantenimiento de cobros.
- Validación del importe y del saldo disponible.
- Protección de relaciones y restricciones existentes.

Cada funcionalidad contiene:
- `spec.md`: especificación funcional.
- `plan.md`: planificación técnica.
- `research.md`: investigación técnica.
- `data-model.md`: modelo de datos y restricciones.
- `quickstart.md`: guía de validación.
- `tasks.md`: propuesta de tareas.
- `contracts/`: documentación de rutas.
- `checklists/`: listas de comprobación de calidad.

## 4. Comparación de herramientas

### OpenSpec

OpenSpec organiza el trabajo mediante cambios (*changes*). Cada cambio dispone de una propuesta, una especificación, un diseño y una lista de tareas.

Una de sus características principales es que permite mantener los cambios activos separados de las especificaciones consolidadas. Una vez documentado y archivado un cambio, su especificación pasa a formar parte de la documentación estable del proyecto.

En esta práctica se ha utilizado para documentar el catálogo de productos y la gestión de inventario.

### GitHub Spec Kit

GitHub Spec Kit sigue un flujo de trabajo estructurado que parte de una especificación funcional y continúa con la planificación técnica, la investigación, el modelo de datos y la generación de tareas.

También permite utilizar una Constitution para establecer principios y restricciones que deben respetarse durante el desarrollo.

En esta práctica se ha utilizado GitHub Copilot como agente integrado en VS Code para generar y revisar los documentos.

Se ha aplicado a la gestión de pedidos y a la facturación y cobros.

### Comparación

| Aspecto | OpenSpec | GitHub Spec Kit |
|---|---|---|
| Organización | Cambios y especificaciones consolidadas | Funcionalidades y fases de trabajo |
| Documento inicial | Propuesta | Especificación |
| Planificación | Diseño del cambio | Plan técnico e investigación |
| Tareas | `tasks.md` | `tasks.md` |
| Contexto del proyecto | `config.yaml` | Constitution |
| Consolidación | Archivado de cambios | Documentos organizados por funcionalidad |
| Enfoque | Gestionar cambios de forma controlada | Guiar el desarrollo desde los requisitos |

## 5. Valoración personal

Durante la práctica he comprobado que ambas herramientas permiten organizar el desarrollo a partir de requisitos funcionales antes de modificar el código.

OpenSpec me ha resultado útil para trabajar con cambios concretos y mantener un historial organizado de propuestas, especificaciones y diseños. Su sistema de archivado permite distinguir los cambios que todavía están en curso de las especificaciones ya consolidadas.

GitHub Spec Kit ofrece un flujo más detallado y estructurado. La separación entre especificación, investigación, planificación técnica, modelo de datos y tareas ayuda a comprender mejor qué implica desarrollar una funcionalidad. La posibilidad de utilizar una Constitution también permite establecer reglas generales para todo el proyecto.

Una diferencia que he observado es que OpenSpec resulta más directo para documentar cambios delimitados, mientras que Spec Kit proporciona más documentos de apoyo para analizar y planificar el trabajo.

En mi opinión, ambas herramientas son complementarias. La elección depende del tamaño del proyecto, del nivel de planificación necesario y de la forma de trabajar del equipo.

## 6. Conclusión

Las cuatro especificaciones permiten documentar distintas áreas de La Pitayera utilizando dos metodologías de desarrollo guiado por especificaciones.

La práctica ha permitido analizar las funcionalidades existentes, identificar sus restricciones y definir criterios de aceptación sin necesidad de implementar cambios en la aplicación.

Los documentos generados sirven como referencia para futuras tareas de mantenimiento y evolución del proyecto.

Las tareas incluidas en las especificaciones representan propuestas de trabajo futuro. No se han ejecutado ni se han realizado cambios funcionales en la aplicación.
