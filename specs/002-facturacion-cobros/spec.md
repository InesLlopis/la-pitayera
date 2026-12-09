# Feature Specification: Gestión de facturas y cobros

**Feature Branch**: `002-facturacion-cobros`

**Created**: `2026-12-09`

**Status**: Draft

**Input**: Gestión funcional de facturación y cobros en La Pitayera, basada
exclusivamente en los modelos, formularios, vistas y plantillas existentes.

## Objetivo

Permitir a usuarios autenticados registrar, consultar, actualizar y eliminar
facturas y cobros vinculados a clientes, conservando las relaciones existentes y
rechazando los importes que las validaciones actuales no admiten.

La gestión se limita a los datos ya disponibles: cliente, número de factura,
concepto, fecha, total, factura asociada, fecha e importe del cobro.

## Usuarios implicados

### Usuario autenticado de la intranet

Usuario con sesión iniciada que accede a las pantallas de facturas y cobros.
El código no diferencia roles adicionales para estas vistas.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Registrar y mantener facturas (Priority: P1)

Un usuario autenticado selecciona un cliente existente, introduce los datos de
una factura y la guarda. También puede consultar y actualizar facturas existentes.

**Why this priority**: La factura es el registro al que se asocian los cobros.

**Independent Test**: Crear una factura válida, consultarla, actualizarla y
comprobar que los valores quedan guardados; probar número repetido e importe no
positivo.

**Acceptance Scenarios**:

1. **Given** un usuario autenticado y un cliente existente, **When** introduce un
   número de factura único, concepto, fecha y total positivo, **Then** se guarda la
   factura y se muestra el mensaje de creación correcta.
2. **Given** un número de factura ya utilizado, **When** se intenta guardar otra
   factura con ese número, **Then** la operación se rechaza por unicidad.
3. **Given** una factura, **When** se introduce un total igual o inferior a cero,
   **Then** el formulario rechaza el valor con el mensaje existente
   "El importe no puede ser inferior a 0.00."
4. **Given** una factura existente, **When** se modifica con datos válidos,
   **Then** los cambios se guardan y se muestra el mensaje de actualización correcta.

---

### User Story 2 - Registrar y mantener cobros (Priority: P1)

Un usuario autenticado selecciona una factura existente e introduce la fecha y el
importe de un cobro. Puede actualizarlo siempre que el importe cumpla las
validaciones actuales.

**Why this priority**: Los cobros se registran asociados a una factura, y el
formulario comprueba el importe frente a la factura y a los demás cobros asociados.

**Independent Test**: Crear un cobro permitido para una factura, editarlo y probar
un importe no positivo y otro que supere el saldo disponible calculado actualmente.

**Acceptance Scenarios**:

1. **Given** una factura existente con importe disponible, **When** se registra un
   cobro con importe positivo que no supera el disponible, **Then** se guarda y se
   muestra el mensaje de creación correcta.
2. **Given** un cobro con importe igual o inferior a cero, **When** se intenta
   guardar, **Then** el formulario lo rechaza con el mensaje existente
   "El importe no puede ser inferior a 0.00."
3. **Given** una factura con cobros ya registrados, **When** se intenta registrar
   un importe superior al total de factura menos la suma de los demás cobros,
   **Then** se rechaza con un mensaje que informa del saldo pendiente disponible.
4. **Given** un cobro existente, **When** se actualiza, **Then** su importe actual
   se excluye de la suma de cobros previos al comprobar el nuevo importe.
5. **Given** un cobro existente y una factura relacionada, **When** se abre su
   página de consulta, **Then** se muestran factura, cliente asociado, fecha e
   importe del cobro.

---

### User Story 3 - Consultar facturas y cobros (Priority: P2)

Un usuario autenticado consulta las listas paginadas y las páginas de detalle de
facturas y cobros.

**Why this priority**: La consulta permite localizar y revisar los registros
existentes antes de mantenerlos.

**Independent Test**: Abrir ambas listas y páginas de detalle con registros
existentes y comprobar la información presentada y la paginación.

**Acceptance Scenarios**:

1. **Given** más de cinco facturas, **When** se abre la lista, **Then** se muestran
   hasta cinco registros por página y controles de navegación cuando correspondan.
2. **Given** más de cinco cobros, **When** se abre la lista, **Then** se muestran
   hasta cinco registros por página y controles de navegación cuando correspondan.
3. **Given** una factura existente, **When** se consulta su página de detalle,
   **Then** se muestran cliente, número, fecha, concepto e importe.
4. **Given** un cobro existente, **When** se consulta su página de detalle,
   **Then** se muestran cliente, factura, fecha e importe.

---

### User Story 4 - Eliminar conservando dependencias (Priority: P2)

Un usuario autenticado solicita eliminar una factura o un cobro y confirma la
operación. El sistema protege los registros que tienen entidades relacionadas.

**Why this priority**: Las relaciones protegidas impiden eliminar facturas o
clientes que todavía son referenciados.

**Independent Test**: Eliminar un cobro existente y comprobar que la factura
permanece; intentar eliminar una factura con cobros y un cliente con facturas.

**Acceptance Scenarios**:

1. **Given** un cobro existente, **When** el usuario confirma su eliminación,
   **Then** el cobro se elimina y se vuelve a la lista de cobros.
2. **Given** una factura con uno o más cobros, **When** se intenta eliminar la
   factura, **Then** la eliminación se bloquea, se muestra un error y la factura
   permanece.
3. **Given** un cliente asociado a una o más facturas, **When** se intenta eliminar
   el cliente, **Then** la eliminación se bloquea y el cliente permanece.

### Edge Cases

- Se intenta crear una factura sin cliente, número, concepto, fecha o total.
- Se utiliza un número de factura ya asignado.
- El número de factura supera los veinte caracteres admitidos.
- Se intenta registrar una factura con total igual o inferior a cero.
- Se intenta registrar un cobro sin factura, fecha o importe.
- Se intenta registrar un cobro con importe igual o inferior a cero.
- El importe del cobro supera el saldo disponible según los demás cobros asociados.
- Se actualiza un cobro y debe excluirse su importe anterior de la suma comparada.
- Se intenta eliminar una factura que tiene cobros asociados.
- Se intenta eliminar un cliente que tiene facturas asociadas.
- Se solicita consultar o actualizar un identificador de registro inexistente.
- Un usuario no autenticado intenta acceder a las pantallas de facturas o cobros.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: El sistema MUST permitir a usuarios autenticados consultar listas de
  facturas y cobros.
- **FR-002**: El sistema MUST mostrar un máximo de cinco registros por página en
  cada lista.
- **FR-003**: El sistema MUST permitir consultar el detalle de una factura mostrando
  cliente, número, fecha, concepto e importe.
- **FR-004**: El sistema MUST permitir consultar el detalle de un cobro mostrando
  cliente asociado, factura, fecha e importe.
- **FR-005**: El sistema MUST permitir crear facturas asociadas a un cliente existente.
- **FR-006**: El sistema MUST permitir actualizar los datos de una factura existente.
- **FR-007**: El número de factura MUST ser único y tener un máximo de veinte
  caracteres.
- **FR-008**: El formulario de factura MUST rechazar totales iguales o inferiores a
  cero con el mensaje de validación existente.
- **FR-009**: El sistema MUST permitir crear cobros asociados a una factura existente.
- **FR-010**: El sistema MUST permitir actualizar cobros existentes.
- **FR-011**: El formulario de cobro MUST rechazar importes iguales o inferiores a
  cero con el mensaje de validación existente.
- **FR-012**: El sistema MUST comparar el importe de un cobro con el total de la
  factura menos la suma de los demás cobros de esa factura.
- **FR-013**: Al actualizar un cobro, el sistema MUST excluir ese mismo cobro de la
  suma de importes previos usada en la comparación.
- **FR-014**: Si el importe solicitado supera el saldo calculado, el sistema MUST
  rechazarlo y mostrar el mensaje del saldo pendiente.
- **FR-015**: El sistema MUST solicitar confirmación antes de eliminar facturas o
  cobros.
- **FR-016**: El sistema MUST impedir eliminar una factura que tenga cobros asociados.
- **FR-017**: El sistema MUST impedir eliminar un cliente que tenga facturas asociadas.
- **FR-018**: Cuando una eliminación se bloquea por dependencias, el sistema MUST
  mostrar el error correspondiente y conservar el registro.
- **FR-019**: Las operaciones funcionales de facturas y cobros MUST requerir que el
  usuario haya iniciado sesión.
- **FR-020**: El sistema MUST mostrar confirmación de éxito después de crear o
  actualizar una factura o un cobro.

### Key Entities *(include if feature involves data)*

- **Cliente**: Persona asociada a facturas. Incluye nombre, apellidos, NIF y email;
  NIF y email son únicos en el modelo. Su eliminación está protegida si tiene
  facturas; también puede estar referenciado por pedidos fuera del alcance directo
  de esta especificación.
- **Factura**: Documento asociado a un cliente. Contiene número único, concepto,
  fecha y total. El total decimal admite hasta diez dígitos y dos decimales; el
  formulario requiere un valor positivo.
- **Cobro**: Registro asociado a una factura, con fecha e importe decimal de hasta
  diez dígitos y dos decimales. El formulario requiere importe positivo y lo limita
  mediante el saldo calculado a partir del total de la factura y los demás cobros.

## Restricciones, errores y dependencias

- La relación Factura-Cliente es obligatoria y usa protección frente a la eliminación
  de Cliente.
- La relación Cobro-Factura es obligatoria y usa protección frente a la eliminación
  de Factura.
- El NIF y el email de Cliente son únicos; el número de Factura es único.
- El número de Factura admite un máximo de veinte caracteres.
- Los importes de Factura y Cobro admiten diez dígitos totales y dos posiciones
  decimales.
- El formulario de Factura y el de Cobro rechazan importes menores o iguales a cero,
  aunque los modelos tengan cero como valor predeterminado.
- Para validar un cobro se calcula el saldo disponible como el total de su factura
  menos la suma de los importes de los otros cobros asociados a ella.
- Al actualizar un cobro, el importe del propio cobro se excluye de esa suma.
- Si el importe solicitado excede el saldo calculado, el formulario añade un error
  en el campo importe e informa del saldo pendiente.
- Los formularios no implementan validaciones de fechas de factura o cobro anteriores
  o posteriores a una fecha de vencimiento; no existe un campo de vencimiento.
- El sistema no define estados de factura o cobro, cálculo de impuestos, canales de
  pago ni actualización automática del total de la factura.
- La protección del Cliente también puede impedir su eliminación cuando haya pedidos
  que lo referencien.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: El 100 % de los escenarios de creación y actualización de factura
  definidos en esta especificación se completa con los valores válidos y rechaza el
  número duplicado o total no positivo.
- **SC-002**: El 100 % de los escenarios de cobro rechaza importes no positivos y
  cualquier importe que exceda el saldo disponible calculado.
- **SC-003**: Cada lista presenta como máximo cinco registros por página y permite
  recorrer las páginas existentes.
- **SC-004**: El 100 % de los intentos de eliminar facturas o clientes con
  dependencias conserva el registro y presenta un error.
- **SC-005**: Las páginas de detalle muestran todos los campos indicados para la
  factura y el cobro.

## Assumptions

- Los usuarios ya tienen credenciales de acceso a la intranet.
- Las facturas se asocian a clientes existentes; los cobros se asocian a facturas
  existentes.
- La fecha de factura y la fecha de cobro usan el valor predeterminado del modelo
  cuando se crea una instancia sin otra fecha.
- El saldo mencionado en esta especificación es exclusivamente el valor calculado
  por la validación del formulario de cobro; no implica un estado persistido ni un
  proceso adicional.
- La especificación cubre facturas, cobros y las dependencias necesarias con Cliente,
  pero no amplía la gestión completa de clientes.
