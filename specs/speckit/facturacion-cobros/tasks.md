# Tareas: Gestión de facturas y cobros

**Entrada**: Documentos de diseño de `specs/002-facturacion-cobros/`

**Prerequisitos**: `plan.md` y `spec.md`; consultar `research.md`,
`data-model.md`, `contracts/http-routes.md` y `quickstart.md`.

**Alcance**: Propuesta hipotética de trabajo futuro. La generación de este
documento no ejecuta pruebas, cambios de aplicación ni migraciones.

**Organización**: Tareas agrupadas por historia de usuario para facilitar entrega
incremental y validación independiente.

## Fase 1: Preparación

**Objetivo**: Confirmar que la aplicación, la configuración y las rutas existentes
son la base para la propuesta, sin agregar dependencias ni inicializar otro proyecto.

- [ ] T001 Confirmar que `billing` está en `INSTALLED_APPS`, que las rutas de factura y cobro están declaradas y que el entorno de pruebas descrito en `specs/002-facturacion-cobros/quickstart.md` coincide con `backend/pitayera_config/settings.py` y `backend/pitayera_config/urls.py`; documentar cualquier discrepancia en el quickstart

## Fase 2: Fundamentos

**Objetivo**: Preparar datos de prueba reutilizables y comprobar el acceso autenticado
antes de validar los flujos.

- [ ] T002 Preparar en `backend/billing/tests.py` datos reutilizables de usuario, Cliente, Factura y Cobro, citando las definiciones canónicas `Cliente.nombre`, `Cliente.apellidos`, `Cliente.nif`, `Cliente.email`, `Factura.cliente`, `Factura.n_factura`, `Factura.concepto`, `Factura.fecha`, `Factura.total`, `Cobro.factura`, `Cobro.fecha` y `Cobro.importe` en `specs/002-facturacion-cobros/data-model.md`, y verificar la redirección de usuarios anónimos en las rutas de factura y cobro

**Punto de control**: Las pruebas pueden preparar relaciones válidas y comprobar
que el acceso a las vistas protegidas requiere sesión.

## Fase 3: User Story 1 - Registrar y mantener facturas (Priority: P1, MVP)

**Objetivo**: Asegurar la creación, consulta y actualización de facturas, respetando
sus validaciones actuales.

**Prueba independiente**: Crear y actualizar una factura válida; comprobar rechazo
de número duplicado, número demasiado largo e importe no positivo.

### Pruebas para User Story 1

- [ ] T003 Añadir en `backend/billing/tests.py` pruebas de creación y actualización de factura, unicidad y longitud del número, campos requeridos y rechazo de total no positivo; usar las reglas canónicas de `Factura.cliente`, `Factura.n_factura`, `Factura.concepto`, `Factura.fecha` y `Factura.total` en `specs/002-facturacion-cobros/data-model.md`

### Implementación para User Story 1

- [ ] T004 Revisar los resultados de T003 y, solo si exponen una brecha, corregirla en `backend/billing/forms.py` o `backend/billing/views.py`; conservar las definiciones canónicas de `Factura.cliente`, `Factura.n_factura`, `Factura.concepto`, `Factura.fecha` y `Factura.total` en `specs/002-facturacion-cobros/data-model.md`

**Punto de control**: La factura se crea y actualiza con datos admitidos, y los
casos rechazados no persisten.

## Fase 4: User Story 2 - Registrar y mantener cobros (Priority: P1)

**Objetivo**: Asegurar la creación y actualización de cobros con la validación de
importe y saldo descrita en la especificación.

**Prueba independiente**: Usar una Factura de prueba, guardar un Cobro permitido y
verificar rechazos por importe no positivo y por exceder el saldo calculado.

### Pruebas para User Story 2

- [ ] T005 Añadir en `backend/billing/tests.py` pruebas de creación y actualización de Cobro, importe no positivo, importe superior al saldo y exclusión del cobro actual durante la edición; contrastar cada campo con `Cobro.factura`, `Cobro.fecha`, `Cobro.importe` y `Factura.total` en `specs/002-facturacion-cobros/data-model.md`

### Implementación para User Story 2

- [ ] T006 Revisar los resultados de T005 y, solo si exponen una brecha, corregirla en `backend/billing/forms.py`, `backend/billing/views.py` o `backend/common/mixins.py`; conservar las definiciones canónicas de `Cobro.factura`, `Cobro.fecha`, `Cobro.importe` y `Factura.total` en `specs/002-facturacion-cobros/data-model.md` y el cálculo de saldo descrito en `specs/002-facturacion-cobros/contracts/http-routes.md`

**Punto de control**: El límite usado es el total de Factura menos otros Cobros;
al editar, el Cobro actual queda excluido. No se crea un saldo persistido.

## Fase 5: User Story 3 - Consultar y paginar (Priority: P2)

**Objetivo**: Verificar listas, páginas de detalle y navegación paginada de facturas
y cobros.

**Prueba independiente**: Consultar más de cinco registros de cada tipo, recorrer
las páginas y verificar las vistas de detalle.

### Pruebas para User Story 3

- [ ] T007 Añadir en `backend/billing/tests.py` pruebas para las listas de Factura y Cobro con más de cinco registros, sus páginas de detalle y los campos expuestos en `specs/002-facturacion-cobros/contracts/http-routes.md`, usando las definiciones canónicas de `Factura.cliente`, `Factura.n_factura`, `Factura.concepto`, `Factura.fecha`, `Factura.total`, `Cobro.factura`, `Cobro.fecha` y `Cobro.importe` en `specs/002-facturacion-cobros/data-model.md`

### Implementación para User Story 3

- [ ] T008 Revisar los resultados de T007 y, solo si exponen una brecha, corregir las vistas en `backend/billing/views.py` o las plantillas `backend/templates/billing/factura_list.html`, `backend/templates/billing/factura_detail.html`, `backend/templates/billing/cobro_list.html` y `backend/templates/billing/cobro_detail.html`, manteniendo el máximo actual de cinco registros por página

**Punto de control**: Las dos listas muestran hasta cinco registros por página y
las vistas de detalle presentan los campos que ya exponen sus plantillas.

## Fase 6: User Story 4 - Eliminar y proteger dependencias (Priority: P2)

**Objetivo**: Comprobar la eliminación permitida de cobros y el bloqueo de borrado
de facturas o clientes con dependencias.

**Prueba independiente**: Eliminar un Cobro, intentar borrar una Factura con
Cobros y un Cliente con Facturas, y verificar tanto los mensajes como los datos.

### Pruebas para User Story 4

- [ ] T009 Añadir en `backend/billing/tests.py` pruebas de eliminación permitida de Cobro y protección de Factura-Cliente y Cobro-Factura; citar las definiciones canónicas `Factura.cliente` y `Cobro.factura` en `specs/002-facturacion-cobros/data-model.md`

### Implementación para User Story 4

- [ ] T010 Revisar los resultados de T009 y, solo si exponen una brecha, corregir el manejo de `ProtectedError` en `backend/common/mixins.py` o las vistas `backend/billing/views.py`, conservando `PROTECT` en las definiciones canónicas `Factura.cliente` y `Cobro.factura` de `specs/002-facturacion-cobros/data-model.md`

**Punto de control**: Los registros con dependencias permanecen almacenados y
se muestra el error ya definido por el mixin compartido.

## Fase 7: Verificación transversal

**Objetivo**: Comprobar la suite completa del dominio y la consistencia de los
documentos tras cualquier cambio futuro aprobado.

- [ ] T011 Ejecutar `python manage.py test billing` desde `backend/`, seguir los pasos manuales de `specs/002-facturacion-cobros/quickstart.md` y actualizar `specs/002-facturacion-cobros/spec.md`, `specs/002-facturacion-cobros/data-model.md` o `specs/002-facturacion-cobros/contracts/http-routes.md` únicamente si el comportamiento aprobado cambia

## Dependencias y orden de ejecución

### Dependencias entre fases

- **Preparación**: no tiene prerequisitos.
- **Fundamentos**: depende de T001 y bloquea las historias por sus datos de prueba
  y comprobación de autenticación.
- **US1**: depende de T002; se puede validar de forma independiente.
- **US2**: depende de T002 y requiere una Factura existente. Puede probarse con los
  datos creados en T002; el flujo de usuario completo presupone una Factura válida.
- **US3**: depende de T002 y requiere registros de prueba; no depende del CRUD de
  otras historias.
- **US4**: depende de T002 y requiere registros relacionados para probar `PROTECT`.
- **Verificación transversal**: depende de todas las historias que se decida entregar.

### Grafo de dependencias

```text
T001 -> T002
        ├──> T003 -> T004 ──┐
        ├──> T005 -> T006 ──┤
        ├──> T007 -> T008 ──┼──> T011
        └──> T009 -> T010 ──┘
```

Las historias pueden validarse con sus propios datos de prueba. US2 depende de una
Factura existente como dato relacionado, pero no requiere que US1 se implemente
primero para ejecutar su validación aislada.

### Oportunidades de paralelismo

- No se marcan tareas `[P]`: todas las pruebas comparten `backend/billing/tests.py`
  y los posibles ajustes pueden afectar formularios, vistas o mixins comunes.
- Las historias son separables por comportamiento, pero los cambios concurrentes
  en el módulo de pruebas tendrían conflictos; conviene ejecutarlas en el orden de
  prioridad y fusionar cada fase antes de continuar.

## Criterios de prueba independientes por historia

- **US1**: factura válida persiste y se actualiza; número repetido/largo e importe
  no positivo se rechazan.
- **US2**: cobro permitido persiste; importe no positivo o superior al saldo se
  rechaza; al editar, se excluye el cobro actual.
- **US3**: ambas listas limitan cada página a cinco elementos; las rutas de detalle
  muestran los campos documentados.
- **US4**: un cobro independiente se elimina; Factura con Cobros y Cliente con
  Facturas no se eliminan y conservan sus registros.

## Estrategia de implementación

### MVP sugerido

Entregar **US1 - Registrar y mantener facturas**: prepara los datos compartidos,
verifica alta y actualización, y corrige solo las discrepancias demostradas.

### Entrega incremental

1. Preparación y fundamentos.
2. US1: facturas.
3. US2: cobros asociados a facturas existentes.
4. US3: consulta, páginas de detalle y paginación.
5. US4: eliminación y relaciones protegidas.
6. Verificación transversal con suite y escenarios del quickstart.
