# Plan técnico: Gestión de facturas y cobros

**Rama**: `002-facturacion-cobros` | **Fecha**: 2026-12-09
**Especificación**: [spec.md](./spec.md)

## Resumen

El diseño describe la funcionalidad existente de facturas y cobros dentro de la
aplicación Django, organizada en `billing`. No introduce endpoints, modelos,
validaciones o reglas adicionales. Los componentes a considerar son `Cliente`,
`Factura` y `Cobro`, sus ModelForms, vistas basadas en clases, rutas, plantillas
HTML y los mixins compartidos para proteger eliminaciones y validar cobros.

El punto técnico distintivo es que el formulario de cobro contrasta el importe
introducido con el saldo que calcula a partir del total de la factura menos los
importes de otros cobros asociados. Al editar, excluye el cobro que se está
modificando. Las relaciones `PROTECT` bloquean eliminaciones que dejarían
referencias dependientes.

## Contexto técnico

**Lenguaje y versión**: Python 3.12 en la imagen Docker del proyecto.

**Dependencias principales**: Django 5.2.18, django-crispy-forms y
crispy-bootstrap5.

**Persistencia**: La configuración Django consultada usa SQLite por defecto.
`requirements.txt` incluye PyMySQL; la documentación del proyecto describe MariaDB
como base de datos de despliegue. Esta funcionalidad no requiere cambios de esquema.

**Pruebas**: Django TestCase mediante `python manage.py test billing`, ejecutado
desde `backend/`. `backend/billing/tests.py` actualmente es un placeholder.

**Plataforma**: Aplicación web Django con intranet y plantillas Django. Las rutas
funcionales requieren sesión autenticada.

**Tipo de proyecto**: Aplicación web monolítica con aplicaciones Django por dominio.

**Rendimiento**: No hay objetivos específicos establecidos. Se conserva la
paginación existente de cinco registros por página.

**Restricciones**: Mantener las entidades y campos existentes, `PROTECT`, la
validación de importes positivos y la regla de saldo implementada. No añadir
estados, vencimientos, impuestos, canales de pago, cálculos adicionales ni API REST.

**Alcance**: CRUD existente de Factura y Cobro; Cliente aparece como relación
obligatoria y dependencia protegida, no como una ampliación de su gestión.

## Control de Constitution

**Resultado antes del diseño**: aprobado.

- **Arquitectura**: se mantienen `billing`, `common`, `pitayera_config` y las
  plantillas compartidas existentes; no se añade una capa nueva.
- **Mantenibilidad**: se respetan los ModelForms, las vistas basadas en clases y
  los mixins compartidos existentes.
- **Seguridad**: se conserva `login_required` para las vistas de Cliente, Factura y
  Cobro; no se definen roles adicionales.
- **Integridad**: se conservan las relaciones Factura-Cliente y Cobro-Factura con
  `PROTECT`, y la unicidad actual.
- **Pruebas y documentación**: el plan identifica la suite Django y los documentos
  técnicos, sin implementarlos en esta fase.
- **Coherencia funcional**: se documentan solamente reglas respaldadas por el código.

No se detectan violaciones que requieran excepciones.

## Estructura existente y componentes afectados

```text
backend/
├── billing/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── admin.py
│   ├── tests.py
│   └── migrations/
├── common/
│   └── mixins.py
├── pitayera_config/
│   ├── settings.py
│   └── urls.py
└── templates/
    ├── billing/
    │   ├── factura_list.html
    │   ├── factura_detail.html
    │   ├── cobro_list.html
    │   └── cobro_detail.html
    └── common/
        ├── base_create_update.html
        ├── base_confirm_delete.html
        └── messages.html
```

### Componentes de aplicación

- **Modelos**: `Cliente`, `Factura` y `Cobro` están definidos en
  `backend/billing/models.py`.
- **Formularios**: `FacturaCreateUpdateForm` y `CobroCreateUpdateForm` definen
  campos y rechazan importes menores o iguales a cero en
  `backend/billing/forms.py`.
- **Vistas**: las listas, páginas de detalle, creación, actualización y eliminación
  están en `backend/billing/views.py`. Las vistas de facturas y cobros están
  protegidas con `login_required`.
- **Validación compartida**: `CobroMixin` aplica el límite por saldo en
  `backend/common/mixins.py`; `DeleteMixin` captura `ProtectedError` y muestra un
  mensaje de error.
- **Rutas**: `backend/pitayera_config/urls.py` publica las rutas con prefijo raíz.
- **Plantillas**: las listas y páginas de detalle están en `backend/templates/billing/`;
  los formularios y confirmaciones reutilizan plantillas comunes.
- **Administración**: los modelos Cliente, Factura y Cobro también están registrados
  en `backend/billing/admin.py`.

## Decisiones técnicas

1. **Interfaz**: documentar las rutas web actuales, no crear una API REST.
2. **Formularios**: mantener los campos de los ModelForms y los mensajes existentes.
3. **Importes positivos**: Factura y Cobro rechazan valores `<= 0` en sus formularios.
4. **Saldo de cobro**: usar exactamente el cálculo implementado: `factura.total`
   menos la suma de otros cobros de esa factura; al editar, excluir el cobro actual.
5. **Error de saldo**: si el importe solicitado supera el saldo calculado, el
   formulario añade el error `El cobro supera el saldo pendiente ({saldo}).`
6. **Relaciones**: mantener `PROTECT` en Factura-Cliente y Cobro-Factura. También
   puede bloquearse Cliente por Pedidos existentes en otro dominio.
7. **Fechas**: describir los valores predeterminados actuales; no añadir reglas de
   fechas anteriores, futuras ni vencimientos.
8. **Pruebas**: usar Django TestCase sin dependencias de testing nuevas.
9. **Esquema**: no se prevén migraciones si los modelos y migraciones existentes
   siguen alineados.

## Plan de fases

### Fase 0 - Investigación

Registrar en `research.md` la implementación ya existente, sus validaciones y las
alternativas descartadas por no corresponder al código o a la Constitution.

### Fase 1 - Diseño y contratos

- Documentar entidades, campos, relaciones y validaciones en `data-model.md`.
- Documentar rutas HTTP existentes y respuestas visibles en
  `contracts/http-routes.md`.
- Preparar un procedimiento reproducible de validación en `quickstart.md`.
- No modificar código, formularios, rutas, plantillas ni migraciones.

### Fase posterior

La creación de tareas e implementación queda fuera de este plan.

## Control de Constitution posterior al diseño

**Resultado**: aprobado. El diseño mantiene la arquitectura Django y limita el
alcance a explicar el comportamiento presente. No incorpora estados, vencimientos,
impuestos, cálculos distintos del saldo actual, ni nuevas reglas o tecnologías.

## Complejidad

No se añaden subsistemas ni dependencias. Se reutilizan las vistas, formularios,
plantillas y mixins presentes.
