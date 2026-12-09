# Modelo de datos funcional

## Pedido

Representa un pedido asociado a un cliente existente.

| Campo | Tipo existente | Restricción |
|---|---|---|
| cliente | ForeignKey a Cliente | PROTECT |
| n_pedido | CharField(20) | único |
| fecha | DateField | por defecto fecha actual; no admite anterior a la actual |
| total | DecimalField(10,2) | por defecto 0.00 |

**Comportamiento**:

- Un pedido solo puede existir con un cliente existente.
- El número de pedido no puede repetirse.
- Un pedido protegido no se elimina mientras tenga detalles asociados.
- No se define ni calcula automáticamente el total desde sus detalles.

## DetallePedido

Representa la relación entre un pedido y un producto.

| Campo | Tipo existente | Restricción |
|---|---|---|
| pedido | ForeignKey a Pedido | PROTECT |
| producto | ForeignKey a Producto | PROTECT |
| cantidad | PositiveIntegerField | debe ser mayor que cero |
| precio_unitario | DecimalField(10,2) | por defecto 0.00 |

**Comportamiento**:

- Un detalle solo puede asociarse a un pedido y un producto existentes.
- La combinación pedido-producto es única.
- El formulario rechaza cero y el mixin rechaza valores menores o iguales a cero.
- No se calcula un importe agregado ni se modifica el total del pedido.

## Relaciones existentes

```text
Cliente 1 ── 0..* Pedido
Pedido 1 ── 0..* DetallePedido
Producto 1 ── 0..* DetallePedido
```

Todas las relaciones críticas usan `PROTECT`. La eliminación solo puede completar
cuando no quedan registros dependientes.

## Reglas de validación

- Cliente, Pedido y Producto son entidades obligatorias en sus relaciones.
- `n_pedido` admite como máximo veinte caracteres y debe ser único.
- Fecha no puede ser anterior a la fecha local actual.
- Cantidad debe ser mayor que cero.
- Pedido y Producto pueden aparecer juntos una sola vez en `DetallePedido`.
- `total` y `precio_unitario` usan decimal con diez dígitos totales y dos decimales.
