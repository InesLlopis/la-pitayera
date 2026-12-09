# Implementation Plan: Gestión de pedidos y detalles

**Branch**: `001-gestion-pedidos` | **Date**: 2026-12-09
**Spec**: [spec.md](./spec.md)

## Summary

El plan valida y, si las pruebas descubren desviaciones, completa la gestión existente
de pedidos y detalles mediante la arquitectura actual de Django. No se añaden modelos,
rutas, reglas de negocio ni cálculos; se reutilizan `Pedido`, `DetallePedido`,
`PedidoCreateUpdateForm`, `DetallePedidoCreateUpdateForm`, las vistas genéricas,
el mixin de protección y las plantillas de intranet existentes.

La ejecución posterior se limitará a asegurar mediante pruebas el comportamiento
documentado: autenticación, creación y actualización, unicidad, validación de fecha y
cantidad, paginación y protección de eliminaciones.

## Technical Context

**Language/Version**: Python 3.11 o versión disponible en el contenedor Django 5.2.

**Primary Dependencies**: Django 5.2, Django templates, django-crispy-forms y
Bootstrap en las plantillas existentes.

**Storage**: MariaDB en Compose; SQLite se mantiene como alternativa local existente.

**Testing**: Django TestCase y Django test runner, sin frameworks adicionales.

**Target Platform**: Aplicación web servida desde Django y Docker Compose.

**Project Type**: Aplicación web Django con templates y panel intranet.

**Performance Goals**: Mantener la paginación existente de cinco elementos por
lista y respuestas interactivas normales para operaciones administrativas.

**Constraints**: Sin API REST nueva, sin modificación de estados o reglas de negocio,
sin cálculo automático de totales y sin cambios en el modelo de datos salvo una
corrección respaldada por la especificación.

**Scale/Scope**: Dos entidades principales, relaciones con Cliente y Producto,
cuatro vistas de consulta y las operaciones CRUD existentes de pedidos y detalles.

## Constitution Check

*GATE: Aprobado antes de la fase de diseño; debe mantenerse válido después del diseño.*

- Arquitectura Django organizada: el plan reutiliza `backend/core/`, `billing` y las
  plantillas compartidas sin introducir capas nuevas.
- Calidad y mantenibilidad: se conservan clases, formularios, mixins y rutas existentes.
- Seguridad y control de acceso: todas las vistas involucradas están protegidas con
  `login_required`; las pruebas deben confirmar el rechazo de usuarios anónimos.
- Integridad de datos: se mantienen `PROTECT`, `unique=True`, `unique_together`,
  `PositiveIntegerField` y las validaciones de formularios existentes.
- Pruebas y documentación: las pruebas se incorporarán a `backend/core/tests.py` y
  se mantendrán actualizados los artefactos de esta funcionalidad.
- Coherencia funcional: no se proponen estados, pagos, descuentos, impuestos,
  cálculos ni flujos nuevos.

**Resultado inicial**: aprobado.

## Project Structure

### Documentation (this feature)

```text
specs/001-gestion-pedidos/
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── http-routes.md
└── checklists/
    └── requirements.md
```

### Source Code (repository root)

```text
backend/
├── core/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── admin.py
│   ├── tests.py
│   └── migrations/
├── billing/
│   └── models.py
├── common/
│   └── mixins.py
├── pitayera_config/
│   └── urls.py
└── templates/
    └── core/
        ├── pedido_list.html
        ├── pedido_detail.html
        ├── detalle_pedido_list.html
        └── detalle_pedido_detail.html
```

**Structure Decision**: Se mantiene una aplicación Django monolítica organizada por
dominios. Pedidos y detalles pertenecen a `core`; Cliente pertenece a `billing`.
Las vistas web, formularios y plantillas existentes son los únicos componentes
adaptables si las pruebas detectan una desviación.

## Decisiones técnicas previstas

1. No crear una API REST; la interfaz existente usa vistas Django y plantillas.
2. No añadir ni modificar migraciones si el modelo actual ya satisface la
   especificación.
3. Mantener las relaciones `PROTECT` existentes para Cliente, Pedido y Producto.
4. Mantener `n_pedido` único y `unique_together=('pedido','producto')`.
5. Mantener `PedidoCreateUpdateForm.clean_fecha()` como validación existente.
6. Mantener `DetallePedidoCreateUpdateForm.clean_cantidad()` y `CantidadMixin`
   como protección contra cantidad cero o negativa.
7. Mantener `DeleteMixin` para transformar `ProtectedError` en mensaje y redirección.
8. Mantener `login_required` en todas las vistas de pedidos y detalles.
9. Añadir pruebas Django centradas en el comportamiento, sin dependencias externas.

## Plan de fases

### Fase 0 - Investigación

Resolver en `research.md` cómo se reflejan los requisitos en el código actual,
qué comportamiento ya existe y qué brechas detectan las pruebas.

### Fase 1 - Diseño

- Documentar entidades y restricciones en `data-model.md`.
- Documentar las rutas HTTP y resultados esperados en `contracts/http-routes.md`.
- Documentar validación manual y automatizada en `quickstart.md`.
- No crear API REST ni contratos externos.

### Fase 2 - Preparación posterior

No se ejecuta `/speckit-tasks` ni implementación en este comando. Los cambios
concretos deberán planificarse posteriormente.

## Complexity Tracking

No existen violaciones de la Constitution que requieran justificación.

## Constitution Check posterior al diseño

**Resultado**: aprobado.

El diseño conserva las aplicaciones y patrones existentes, no introduce nuevos
servicios ni reglas y limita las verificaciones a Django TestCase y la intranet.
