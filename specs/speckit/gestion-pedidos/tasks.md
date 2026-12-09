> **Alcance de esta práctica:** Este documento representa una
> planificación hipotética de validación e implementación futura.
> La entrega actual es exclusivamente documental. No se ejecutarán
> las tareas T001–T011, no se modificarán archivos de código y no
> se implementarán funcionalidades.

# Tasks: Gestión de pedidos y detalles

**Input**: Documentos de diseño en `specs/001-gestion-pedidos/`

**Prerequisitos**: `plan.md`, `spec.md`, `research.md`, `data-model.md`,
`contracts/http-routes.md` y `quickstart.md`.

**Organización**: Tareas agrupadas por historia de usuario para permitir
implementación y verificación incremental.

## Fase 1: Preparación

**Objetivo**: Confirmar que el entorno y las convenciones existentes permiten
ejecutar las pruebas Django previstas.

- [ ] T001 Ejecutar la prueba base `python manage.py test core` desde `backend/` y anotar cualquier bloqueo preexistente en `specs/001-gestion-pedidos/quickstart.md`

## Fase 2: Fundamentos

**Objetivo**: Disponer de una base de pruebas autenticada antes de validar las
historias.

- [ ] T002 Añadir a `backend/core/tests.py` la configuración reutilizable de usuario autenticado, datos mínimos Cliente/Producto/Categoría y una comprobación de que las rutas de pedidos y detalles redirigen a login para usuarios anónimos

**Punto de control**: Las pruebas pueden crear los datos relacionados y distinguir
acceso autenticado de anónimo.

## Fase 3: User Story 1 - Registrar un pedido (Priority: P1, MVP)

**Objetivo**: Verificar la creación de pedidos y las validaciones efectivamente
respaldadas por el modelo y formulario.

**Prueba independiente**: Crear un pedido válido y comprobar su persistencia y
mensaje; probar además fecha anterior y número duplicado.

### Pruebas para User Story 1

- [ ] T003 [US1] Añadir en `backend/core/tests.py` pruebas de creación válida, unicidad de `n_pedido`, rechazo de fecha anterior y rechazo de datos obligatorios, citando las definiciones canónicas `Pedido.cliente`, `Pedido.n_pedido`, `Pedido.fecha` y `Pedido.total` en `specs/001-gestion-pedidos/data-model.md`

### Implementación para User Story 1

- [ ] T004 [US1] Ejecutar las pruebas US1 y, solo si alguna falla, corregir la causa en `backend/core/forms.py`, `backend/core/views.py` o `backend/core/models.py` sin cambiar las reglas canónicas documentadas para `Pedido.cliente`, `Pedido.n_pedido`, `Pedido.fecha` y `Pedido.total` en `specs/001-gestion-pedidos/data-model.md`

**Punto de control**: La historia queda verificada si se guarda un pedido válido y
los datos fuera de las restricciones documentadas se rechazan.

## Fase 4: User Story 2 - Registrar detalles de pedido (Priority: P1)

**Objetivo**: Verificar creación, actualización y restricciones del detalle de
pedido sin introducir cálculo del total.

**Prueba independiente**: Crear un detalle válido; comprobar cantidad inválida y
duplicación de pedido-producto.

### Pruebas para User Story 2

- [ ] T005 [US2] Añadir en `backend/core/tests.py` pruebas de creación de detalle válido, cantidad cero/negativa, referencias obligatorias y duplicación pedido-producto, citando las definiciones canónicas `DetallePedido.pedido`, `DetallePedido.producto`, `DetallePedido.cantidad` y `DetallePedido.precio_unitario` en `specs/001-gestion-pedidos/data-model.md`

### Implementación para User Story 2

- [ ] T006 [US2] Ejecutar las pruebas US2 y, solo si alguna falla, corregir la causa en `backend/core/forms.py`, `backend/core/views.py` o `backend/core/models.py` sin alterar `DetallePedido.pedido`, `DetallePedido.producto`, `DetallePedido.cantidad` ni `DetallePedido.precio_unitario`, cuyas reglas canónicas constan en `specs/001-gestion-pedidos/data-model.md`

**Punto de control**: El detalle se persiste solo con relaciones existentes y
valores permitidos; no se deriva ni recalcula el total del pedido.

## Fase 5: User Story 3 - Consultar y actualizar (Priority: P2)

**Objetivo**: Comprobar listados, detalle individual, paginación y modificación de
pedidos y detalles.

**Prueba independiente**: Consultar páginas con más de cinco registros, abrir
registros individuales y actualizar datos válidos.

### Pruebas para User Story 3

- [ ] T007 [US3] Añadir en `backend/core/tests.py` pruebas de consulta, paginación de cinco registros por página y actualización válida de pedidos y detalles, incluyendo los campos canónicos `Pedido.cliente`, `Pedido.n_pedido`, `Pedido.fecha`, `Pedido.total`, `DetallePedido.pedido`, `DetallePedido.producto`, `DetallePedido.cantidad` y `DetallePedido.precio_unitario` descritos en `specs/001-gestion-pedidos/data-model.md`

### Implementación para User Story 3

- [ ] T008 [US3] Ejecutar las pruebas US3 y, solo si alguna falla, corregir el comportamiento de consulta o actualización en `backend/core/views.py` o las plantillas `backend/templates/core/pedido_list.html`, `backend/templates/core/pedido_detail.html`, `backend/templates/core/detalle_pedido_list.html` y `backend/templates/core/detalle_pedido_detail.html`

**Punto de control**: Ambas listas presentan como máximo cinco registros por
página, se pueden consultar los registros y se actualizan conservando validaciones.

## Fase 6: User Story 4 - Eliminar protegiendo dependencias (Priority: P2)

**Objetivo**: Verificar la eliminación permitida de detalles y el bloqueo con
mensaje cuando existen registros dependientes.

**Prueba independiente**: Eliminar un detalle permitido e intentar borrar pedido,
cliente y producto que tengan dependencias.

### Pruebas para User Story 4

- [ ] T009 [US4] Añadir en `backend/core/tests.py` pruebas de eliminación de detalle y de protección para pedido, cliente y producto, citando las relaciones canónicas `Pedido.cliente`, `DetallePedido.pedido` y `DetallePedido.producto` en `specs/001-gestion-pedidos/data-model.md`

### Implementación para User Story 4

- [ ] T010 [US4] Ejecutar las pruebas US4 y, solo si alguna falla, corregir el manejo de dependencias en `backend/common/mixins.py` o las vistas `backend/core/views.py` y `backend/billing/views.py`, conservando `PROTECT` en las relaciones canónicas `Pedido.cliente`, `DetallePedido.pedido` y `DetallePedido.producto` de `specs/001-gestion-pedidos/data-model.md`

**Punto de control**: Las relaciones protegidas permanecen intactas y el usuario
recibe el mensaje existente al bloquearse una eliminación.

## Fase 7: Pulido y verificación transversal

**Objetivo**: Ejecutar la validación completa y mantener coherentes los documentos.

- [ ] T011 Ejecutar `python manage.py test core` desde `backend/` y seguir los escenarios manuales de `specs/001-gestion-pedidos/quickstart.md`; si cambia el comportamiento documentado, actualizar `specs/001-gestion-pedidos/spec.md`, `specs/001-gestion-pedidos/data-model.md` y `specs/001-gestion-pedidos/contracts/http-routes.md`

## Dependencias y orden de ejecución

### Dependencias entre fases

- **Preparación**: no depende de otras tareas.
- **Fundamentos**: depende de T001 y bloquea las historias por sus datos y usuario
  de prueba.
- **US1**: depende de T002; no depende de US2.
- **US2**: depende de T002; puede verificarse sin completar US1 al crear sus datos
  relacionados dentro de sus pruebas.
- **US3**: depende de T002; puede verificarse de forma independiente.
- **US4**: depende de T002; sus pruebas crean los registros dependientes requeridos.
- **Pulido**: depende de todas las historias que se decida entregar.

### Grafo de dependencias

```text
T001 -> T002
        ├──> T003 -> T004 ──┐
        ├──> T005 -> T006 ──┤
        ├──> T007 -> T008 ──┼──> T011
        └──> T009 -> T010 ──┘
```

Las historias no dependen funcionalmente unas de otras, aunque las tareas de prueba
se mantienen secuenciales porque comparten `backend/core/tests.py`.

### Oportunidades de paralelismo

- No hay tareas marcadas `[P]`: las pruebas de todas las historias comparten
  `backend/core/tests.py` y las posibles correcciones pueden afectar formularios o
  vistas compartidos.
- Una vez completado T002, los análisis de cada historia son independientes; la
  edición puede paralelizarse únicamente si se separan los cambios de archivo y se
  integra cuidadosamente la suite común.

## Ejemplos de pruebas independientes

- **US1**: crear pedido válido; verificar persistencia; enviar fecha pasada y
  número repetido y comprobar que no se crean registros inválidos.
- **US2**: crear detalle válido; probar cantidad cero/negativa y la combinación
  pedido-producto repetida; verificar que no se persisten.
- **US3**: cargar más de cinco pedidos y detalles; recorrer páginas; consultar y
  actualizar un pedido y un detalle existentes.
- **US4**: eliminar un detalle independiente; intentar eliminar un pedido con
  detalles, un cliente con pedidos y un producto con detalles; verificar mensaje y
  persistencia de los registros protegidos.

## Estrategia de implementación

### MVP sugerido

Entregar **US1 - Registrar un pedido**: preparar el usuario/datos de prueba,
verificar creación, fecha y unicidad, y corregir solo brechas demostradas.

### Entrega incremental

1. Preparación y fundamentos.
2. US1 para creación de pedidos.
3. US2 para detalles de pedido.
4. US3 para consulta, paginación y actualización.
5. US4 para eliminaciones protegidas.
6. Ejecutar validación completa y los escenarios manuales.

Cada historia debe pasar sus pruebas antes de iniciar la siguiente fase de trabajo.
