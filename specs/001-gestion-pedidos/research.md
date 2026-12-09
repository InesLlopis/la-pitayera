# Investigación técnica

## Decisión: reutilizar el CRUD Django existente

**Elección**: Mantener las vistas basadas en `ListView`, `DetailView`, `CreateView`,
`UpdateView` y `DeleteView` ya implementadas para pedidos y detalles.

**Rationale**: Estas vistas cubren consulta, creación, actualización y eliminación
mediante las convenciones existentes del proyecto y usan las plantillas compartidas.

**Alternativas consideradas**:

- Crear una API REST: no se necesita para la especificación y la aplicación actual usa
  templates Django.
- Implementar una nueva capa de servicios: añadiría complejidad sin una necesidad
  demostrada por el alcance actual.
- Introducir nuevas entidades de estado: no está respaldado por el código ni por la
  especificación.

## Decisión: conservar las relaciones PROTECT

**Elección**: Mantener `on_delete=models.PROTECT` en Pedido-Cliente,
Pedido-DetallePedido, Producto-DetallePedido y las relaciones dependientes existentes.

**Rationale**: Las claves impiden eliminaciones que romperían relaciones existentes.
`DeleteMixin` gestiona `ProtectedError` y muestra un mensaje sin realizar el borrado.

**Alternativas consideradas**:

- Eliminación en cascada: permitiría borrar dependencias y contradeciría la integridad
  protectora documentada.
- Eliminación lógica: introduciría estados y migraciones no existentes.

## Decisión: conservar las restricciones únicas existentes

**Elección**: Mantener `n_pedido` único y la combinación única pedido-producto mediante
`unique_together`.

**Rationale**: Las restricciones están respaldadas por los modelos y las migraciones,
pero deben verificarse mediante pruebas de formularios y vistas.

**Alternativas consideradas**:

- Permitir pedidos o detalles duplicados: no es compatible con el modelo actual.
- Añadir una clave alternativa compuesta: duplicaría la restricción existente.

## Decisión: usar Django TestCase

**Elección**: Añadir o completar pruebas en `backend/core/tests.py` usando
`django.test.TestCase`, el cliente de pruebas y `django.contrib.auth`.

**Rationale**: Es el mecanismo nativo del proyecto y no requiere dependencias nuevas.

**Alternativas consideradas**:

- pytest-django: no está configurado ni forma parte de las dependencias documentadas.
- Pruebas manuales únicamente: no cubren regresiones de forma repetible.

## Brechas conocidas que deben verificarse

- No existen pruebas específicas para pedidos y detalles en `core/tests.py`.
- Deben verificarse usuarios autenticados y anónimos.
- Debe comprobarse que la validación de fecha rechaza fechas anteriores.
- Debe comprobarse que cantidad cero y negativa no se persisten.
- Deben comprobarse duplicados de número de pedido y pedido-producto.
- Deben comprobarse mensajes y conservación de datos ante `ProtectedError`.
- No se requieren migraciones si las restricciones actuales están implementadas y
  la migración contiene `unique_together`.
