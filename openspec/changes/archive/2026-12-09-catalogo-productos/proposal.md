
# Proposal

## Why

La aplicación La Pitayera dispone de funcionalidades para gestionar productos y categorías, pero es necesario documentar de forma clara los requisitos y comportamientos de este catálogo. Esta especificación permitirá describir y mantener una referencia de las funcionalidades existentes.

## What Changes

- Documentar la gestión de categorías de productos.
- Documentar la gestión de productos y su relación con las categorías.
- Especificar los requisitos y criterios de aceptación de estas funcionalidades.
- Recoger los casos límite y errores derivados de las restricciones existentes en los modelos.

## Capabilities

### New Capabilities

- `catalogo-productos`: gestión de categorías y productos del catálogo.

### Modified Capabilities

Ninguna. No existen especificaciones anteriores que deban modificarse.

## Impact

- Aplicación Django, especialmente los modelos `Categoria` y `Producto` de `core`.
- Vistas y rutas relacionadas con la gestión de categorías y productos.
- Templates Django utilizados para las operaciones del catálogo.
- No se modificará el código funcional de la aplicación.
