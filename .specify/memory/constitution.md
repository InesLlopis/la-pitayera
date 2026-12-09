<!--
Sync Impact Report:
- Version change: none -> 1.0.0
- Modified principles: none
- Added sections: Core Principles (I-VI), Restricciones técnicas,
  Flujo de desarrollo y control de calidad
- Removed sections: none
- Deferred TODOs: none
-->

# La Pitayera Constitution

## Core Principles

### I. Arquitectura Django organizada

La aplicación MUST organizar la lógica por aplicaciones Django y respetar la separación
existente entre configuración, modelos, vistas, formularios y plantillas. Las
funcionalidades de productos, categorías, inventario, pedidos, clientes, facturas y
cobros MUST permanecer alineadas con los dominios que ya representan en el proyecto.
Las plantillas Django MUST actuar como presentación y los componentes reutilizables
MUST evitar duplicar lógica de negocio. Esta organización mantiene una base comprensible
y facilita localizar y mantener cada responsabilidad.

### II. Calidad y mantenibilidad

Cada cambio MUST usar nombres claros, código legible y estilos coherentes dentro del
módulo afectado. La duplicación significativa MUST eliminarse mediante abstracciones
simples solo cuando exista una responsabilidad compartida real. El comportamiento
existente MUST preservarse salvo que la especificación aprobada indique explícitamente
una modificación. La complejidad añadida MUST estar justificada por una necesidad
identificable del proyecto.

### III. Seguridad y control de acceso

Las operaciones administrativas MUST quedar restringidas a usuarios autorizados.
Las vistas, formularios y operaciones de datos MUST validar entradas y rechazar
acciones no autorizadas antes de modificar el sistema. Las credenciales, claves secretas
y datos sensibles MUST permanecer fuera del control de versiones. El código MUST evitar
exponer datos internos o mensajes de error innecesarios al usuario.

### IV. Integridad de los datos

Las operaciones sobre productos, categorías, inventario, pedidos, clientes, facturas y
cobros MUST conservar relaciones válidas y restricciones consistentes con el modelo
existente. Las actualizaciones que afecten a varios datos relacionados MUST aplicarse
de forma coherente y evitar estados parciales. Los cambios de esquema en MariaDB MUST
mantener la relación entre los modelos Django, las migraciones y la documentación
de base de datos. Las decisiones sobre reglas de negocio MUST derivarse de requisitos
documentados y no añadirse por suposición.

### V. Pruebas y documentación

Los cambios MUST incluir o actualizar pruebas cuando modifiquen comportamiento
observable. Las pruebas deben cubrir el caso principal y los riesgos relevantes para
el módulo afectado. El código nuevo MUST documentarse mediante nombres, comentarios
solo cuando aporten contexto no evidente y documentación de proyecto cuando cambie
una funcionalidad, configuración o modelo existente. La documentación técnica y
funcional MUST mantenerse sincronizada con el estado implementado.

### VI. Coherencia funcional

Las especificaciones y modificaciones MUST respetar las funcionalidades implementadas
del proyecto y no introducir tecnologías, flujos ni reglas de negocio no aprobados.
Las ampliaciones de catálogo, cuentas, carrito, administración o pedidos MUST partir
del estado real del repositorio y declarar cualquier dependencia nueva. La interfaz
MUST mantener coherencia visual con la guía de estilo del proyecto y ser usable en
móvil, tablet y escritorio.

## Restricciones técnicas

- Django y Python MUST ser el entorno de backend del proyecto.
- Las vistas funcionales MUST usar las plantillas Django existentes o documentadas.
- React no se considerará en estas especificaciones salvo para cambios ya definidos
  como parte del frontend del proyecto.
- MariaDB MUST ser la base de datos objetivo; SQLite solo se aceptará para desarrollo
  local o pruebas cuando la configuración existente lo permita.
- Docker Compose MUST seguir siendo el método documentado para ejecutar el entorno
  integrado cuando afecte al despliegue o configuración del proyecto.
- Los cambios MUST conservar compatibilidad con las dependencias y convenciones ya
  presentes en el repositorio.

## Flujo de desarrollo y control de calidad

- Toda modificación MUST partir de un requisito verificable y mantener el alcance
  limitado a la especificación aprobada.
- Antes de considerar completada una modificación, MUST ejecutarse la suite de pruebas
  relevante y la comprobación funcional mínima para el área afectada.
- Las revisiones MUST verificar arquitectura, seguridad, integridad de datos,
  mantenibilidad, documentación y coherencia funcional.
- Las decisiones que afecten al modelo de datos, a la seguridad o a reglas existentes
  MUST quedar documentadas y revisadas antes de su implementación.
- Los archivos generados automáticamente MUST distinguirse de los cambios manuales
  y no se sobrescribirán sin revisar su origen.

## Governance

Esta Constitution supersedes las prácticas locales que contradigan sus principios.
Toda enmienda MUST documentar el motivo, los principios modificados y el impacto sobre
las especificaciones existentes. Las versiones siguen Semantic Versioning:

- MAJOR para cambios incompatibles o eliminación/redefinición de principios.
- MINOR para incorporación de principios, secciones o ampliación material de reglas.
- PATCH para aclaraciones, correcciones de texto o refinamientos no funcionales.

Cada revisión MUST comprobar que el cambio cumple esta Constitution y que las
especificaciones derivadas no contienen reglas no aprobadas ni contradicciones con el
repositorio. Las excepciones MUST justificarse por escrito y registrarse con el alcance
y la duración de su vigencia.

**Version**: 1.0.0 | **Ratified**: 2026-12-09 | **Last Amended**: 2026-12-09
