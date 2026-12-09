# Feature Specification: Gestión de pedidos y detalles

**Feature Branch**: `001-gestion-pedidos`

**Created**: `2026-12-09`

**Status**: Draft

**Input**: Gestión funcional de pedidos y sus detalles en La Pitayera, basada exclusivamente en los modelos, formularios, vistas y plantillas existentes.

## Objetivo

Permitir a un usuario autenticado consultar, crear, actualizar y eliminar pedidos y
detalles de pedido dentro de la administración funcional de La Pitayera.

El proceso debe:

- Asociar cada pedido con un cliente existente.
- Registrar un número de pedido, una fecha y un importe total.
- Asociar cada detalle con un pedido y un producto existentes.
- Registrar la cantidad y el precio unitario de cada detalle.
- Impedir datos duplicados o eliminaciones que dejarían relaciones dependientes.

## Usuarios implicados

### Administrador o usuario autorizado

Usuario autenticado que accede a la intranet de la aplicación. Puede gestionar
pedidos y detalles de pedido desde las listas, formularios y páginas de detalle.

Las operaciones de consulta, creación, modificación y eliminación no son visibles
para usuarios no autenticados.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Registrar un pedido (Priority: P1)

Un usuario autorizado selecciona la opción de crear pedido, elige un cliente
existente, introduce un número de pedido, una fecha y el importe total, y guarda
el registro.

**Why this priority**: Un pedido es la entidad principal necesaria antes de registrar
sus detalles.

**Independent Test**: Puede probarse creando un pedido válido y verificando que
aparece en la lista y conserva sus datos.

**Acceptance Scenarios**:

1. **Given** un usuario autenticado y un cliente existente,
   **When** completa cliente, número de pedido, fecha actual o posterior y total,
   **Then** el pedido se registra y se muestra el mensaje de creación correcta.
2. **Given** un usuario autenticado,
   **When** introduce una fecha anterior a la fecha actual,
   **Then** la creación se rechaza con el mensaje "La fecha del pedido no puede ser anterior a la actual."
3. **Given** un número de pedido ya registrado,
   **When** se intenta crear otro pedido con el mismo número,
   **Then** la operación se rechaza por la restricción de número único.

---

### User Story 2 - Registrar detalles de pedido (Priority: P1)

Un usuario autorizado crea un detalle seleccionando un pedido y un producto,
indicando cantidad y precio unitario.

**Why this priority**: Los detalles representan la relación entre pedidos y
productos y permiten documentar los productos incluidos en cada pedido.

**Independent Test**: Puede probarse creando un detalle válido y comprobando que
aparece en la lista y en su página de detalle.

**Acceptance Scenarios**:

1. **Given** un pedido y un producto existentes,
   **When** se introduce una cantidad mayor que cero y un precio unitario válido,
   **Then** el detalle se registra y se muestra el mensaje de creación correcta.
2. **Given** un detalle con cantidad cero,
   **When** se intenta guardar,
   **Then** el formulario rechaza el valor con "La cantidad de productos del pedido no puede ser 0."
3. **Given** un pedido y un producto ya asociados mediante un detalle,
   **When** se intenta crear otro detalle con la misma combinación,
   **Then** la operación se rechaza por la restricción de unicidad.

---

### User Story 3 - Consultar y actualizar pedidos y detalles (Priority: P2)

Un usuario autorizado navega por las listas paginadas, abre un pedido o detalle,
consulta sus datos y puede modificar los campos editables.

**Why this priority**: La consulta y actualización permiten mantener los registros
correctos después de su creación.

**Independent Test**: Puede probarse editando un pedido o detalle válido y
comprobando el dato actualizado y el mensaje correspondiente.

**Acceptance Scenarios**:

1. **Given** pedidos registrados,
   **When** el usuario abre la lista de pedidos,
   **Then** se muestran cinco registros como máximo por página y un enlace de
   creación.
2. **Given** un pedido existente,
   **When** se cambia uno de sus datos válidos y se guarda,
   **Then** el pedido se actualiza y se muestra el mensaje de actualización correcta.
3. **Given** un detalle existente,
   **When** se cambia una cantidad válida o el precio unitario y se guarda,
   **Then** el detalle se actualiza y se muestra el mensaje de actualización correcta.

---

### User Story 4 - Eliminar con protección de dependencias (Priority: P2)

Un usuario autorizado solicita eliminar un pedido o detalle y recibe una
confirmación. El sistema debe impedir borrados cuando otra entidad depende del
registro.

**Why this priority**: La protección evita dejar relaciones huérfanas o eliminar
clientes, productos o pedidos utilizados por otros registros.

**Independent Test**: Puede probarse eliminando un detalle independiente y
intentando eliminar un pedido, cliente o producto protegido por dependencias.

**Acceptance Scenarios**:

1. **Given** un detalle sin dependencias,
   **When** el usuario confirma su eliminación,
   **Then** el detalle se elimina y se vuelve a la lista de detalles.
2. **Given** un pedido que tiene uno o más detalles,
   **When** se intenta eliminar el pedido,
   **Then** la eliminación se rechaza y se mantiene el pedido.
3. **Given** un cliente que tiene pedidos,
   **When** se intenta eliminar el cliente,
   **Then** la eliminación se rechaza y se mantiene el cliente.
4. **Given** un producto que tiene detalles de pedido,
   **When** se intenta eliminar el producto,
   **Then** la eliminación se rechaza y se mantiene el producto.

### Edge Cases

- Se intenta crear un pedido sin cliente.
- Se intenta crear un pedido sin número o sin fecha.
- Se introduce un número de pedido con más de veinte caracteres.
- Se introduce una fecha anterior a la actual.
- Se intenta crear un detalle sin pedido.
- Se intenta crear un detalle sin producto.
- Se introduce una cantidad negativa, cero o vacía.
- Se repite la combinación pedido y producto en otro detalle.
- Se solicita eliminar un pedido con detalles asociados.
- Se solicita eliminar un cliente usado por un pedido.
- Se solicita eliminar un producto usado por un detalle de pedido.
- Se solicita eliminar un detalle que ya no existe.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: El sistema MUST permitir a usuarios autenticados consultar una lista
  paginada de pedidos.
- **FR-002**: El sistema MUST permitir consultar los datos de un pedido específico.
- **FR-003**: El sistema MUST permitir crear un pedido con cliente, número de pedido,
  fecha y importe total.
- **FR-004**: El sistema MUST impedir registros de pedido que reutilicen un número
  de pedido existente.
- **FR-005**: El sistema MUST rechazar en la creación y actualización de pedidos una
  fecha anterior a la fecha actual.
- **FR-006**: El sistema MUST permitir actualizar los campos de un pedido existente.
- **FR-007**: El sistema MUST solicitar confirmación antes de eliminar un pedido.
- **FR-008**: El sistema MUST impedir la eliminación de un pedido cuando existen
  detalles asociados.
- **FR-009**: El sistema MUST permitir a usuarios autenticados consultar una lista
  paginada de detalles de pedido.
- **FR-010**: El sistema MUST permitir consultar los datos de un detalle específico.
- **FR-011**: El sistema MUST permitir crear un detalle asociado a un pedido y un
  producto existentes.
- **FR-012**: El sistema MUST registrar cantidad y precio unitario en cada detalle.
- **FR-013**: El sistema MUST rechazar cantidades iguales a cero.
- **FR-014**: El sistema MUST impedir dos detalles con la misma combinación de pedido
  y producto.
- **FR-015**: El sistema MUST permitir actualizar los campos de un detalle existente.
- **FR-016**: El sistema MUST solicitar confirmación antes de eliminar un detalle.
- **FR-017**: El sistema MUST permitir eliminar un detalle que no tenga dependencias.
- **FR-018**: El sistema MUST impedir la eliminación de un cliente utilizado por
  pedidos existentes.
- **FR-019**: El sistema MUST impedir la eliminación de un producto utilizado por
  detalles de pedido existentes.
- **FR-020**: El sistema MUST mostrar un mensaje de error en pantalla cuando una
  eliminación se bloquea por dependencias.
- **FR-021**: El sistema MUST conservar el registro protegido cuando la eliminación
  no puede completarse.
- **FR-022**: El sistema MUST mostrar confirmación de éxito al crear o actualizar
  pedidos y detalles.

### Key Entities *(include if feature involves data)*

- **Pedido**: Representa un pedido asociado a un cliente. Contiene número de pedido,
  fecha e importe total.
- **DetallePedido**: Representa la relación entre un pedido y un producto. Contiene
  cantidad y precio unitario.
- **Cliente**: Entidad existente asociada al pedido; su eliminación está protegida
  mientras tenga pedidos.
- **Producto**: Entidad existente asociada a los detalles de pedido; su eliminación
  está protegida mientras tenga detalles.

## Restricciones y errores comprobables

- El número de pedido MUST tener como máximo veinte caracteres y MUST ser único.
- La cantidad MUST utilizar el formato numérico entero positivo admitido por el
  sistema.
- Una cantidad negativa, cero o vacía MUST rechazarse o impedirse.
- El importe total, el precio unitario y los precios MUST permitir como máximo diez
  dígitos totales y dos posiciones decimales, según las restricciones existentes.
- Los campos Pedido, Producto y Cliente MUST requerir entidades existentes.
- La combinación Pedido y Producto MUST ser única en los detalles.
- Pedido MUST protegerse frente a la eliminación mientras tenga detalles asociados.
- Cliente y Producto MUST protegerse frente a eliminaciones utilizadas por pedidos
  o detalles.
- Los errores de dependencia MUST mostrarse sin eliminar el registro protegido.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: El 100 % de los usuarios autenticados puede completar la creación de
  un pedido válido en una única sesión de trabajo.
- **SC-002**: El 100 % de las operaciones con número de pedido duplicado son
  rechazadas.
- **SC-003**: El 100 % de las combinaciones pedido-producto duplicadas son
  rechazadas.
- **SC-004**: El 100 % de los intentos de eliminar un pedido, cliente o producto con
  dependencias conserva el registro protegido.
- **SC-005**: Una lista muestra como máximo cinco registros por página y permite
  navegar a cada registro mostrado.
- **SC-006**: Al menos el 95 % de las tareas principales de consulta, creación,
  actualización y eliminación permitida se completan sin ayuda técnica.

## Assumptions

- Los usuarios implicados ya disponen de credenciales válidas y pueden iniciar sesión.
- Las entidades relacionadas, como clientes y productos, existen antes de crear
  pedidos o detalles.
- La fecha actual del servidor constituye el límite inferior para pedidos creados
  o actualizados.
- Las eliminaciones se realizan desde las pantallas de administración funcional
  existentes.
- No se define un nuevo flujo de compra para clientes finales; la especificación se
  limita a la gestión existente de pedidos y detalles.
- No se presupone cálculo automático del total del pedido ni actualización automática
  del importe a partir de sus detalles.
