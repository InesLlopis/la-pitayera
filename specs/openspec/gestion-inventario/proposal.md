
# Proposal

## Why

La Pitayera dispone de entidades para registrar los tipos de movimientos y los movimientos de inventario, pero es necesario documentar su finalidad y comportamiento dentro de la aplicación. Esta especificación permitirá disponer de una referencia clara de las funcionalidades existentes relacionadas con el inventario.

## What Changes

- Documentar la gestión de los tipos de movimiento de inventario.
- Documentar la gestión de los movimientos de inventario.
- Especificar los requisitos y criterios de aceptación comprobables.
- Recoger las restricciones y los casos límite respaldados por el código existente.

## Capabilities

### New Capabilities

- `gestion-inventario`: gestión de los tipos de movimiento y de los registros de movimientos de inventario.

### Modified Capabilities

Ninguna. No existen especificaciones anteriores de inventario que deban modificarse.

## Impact

- Aplicación Django, especialmente los modelos `TipoMovimiento` y `MovimientoInventario` de `core`.
- Vistas y rutas relacionadas con la gestión del inventario.
- Templates Django utilizados para estas funcionalidades.
- No se modificarán el código funcional ni la estructura de la base de datos.
