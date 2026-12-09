# catalogo-productos Specification

## Purpose

Documentar el comportamiento del catálogo de La Pitayera, que permite gestionar las categorías y los productos, así como mantener la relación entre ambos elementos y respetar las restricciones de integridad de los datos.

## Requirements

### Requirement: Gestión de categorías

El sistema SHALL permitir a los usuarios autenticados consultar, crear, modificar y eliminar categorías mediante las funcionalidades de gestión disponibles.

#### Scenario: Consultar categorías
- **WHEN** un usuario autenticado accede al listado de categorías
- **THEN** el sistema muestra las categorías registradas.

#### Scenario: Crear una categoría
- **WHEN** un usuario autenticado utiliza la funcionalidad de creación de categorías y envía el formulario
- **THEN** el sistema procesa la solicitud de creación de una categoría.

#### Scenario: Modificar una categoría
- **WHEN** un usuario autenticado modifica una categoría existente mediante el formulario correspondiente
- **THEN** el sistema procesa la solicitud de actualización de esa categoría.

### Requirement: Gestión de productos

El sistema SHALL permitir a los usuarios autenticados consultar, crear, modificar y eliminar productos mediante las funcionalidades de gestión disponibles.

#### Scenario: Consultar productos
- **WHEN** un usuario autenticado accede al listado de productos
- **THEN** el sistema muestra los productos registrados.

#### Scenario: Crear un producto
- **WHEN** un usuario autenticado utiliza la funcionalidad de creación de productos y envía el formulario
- **THEN** el sistema procesa la solicitud de creación del producto.

#### Scenario: Modificar un producto
- **WHEN** un usuario autenticado modifica un producto existente mediante el formulario correspondiente
- **THEN** el sistema procesa la solicitud de actualización de ese producto.

### Requirement: Identificador SKU único

El sistema SHALL mantener la unicidad del SKU de los productos registrados.

#### Scenario: Registrar un SKU duplicado
- **WHEN** se intenta guardar un producto con un SKU que ya está registrado
- **THEN** la operación no puede completarse porque el SKU debe ser único.

### Requirement: Relación entre productos y categorías

El sistema SHALL mantener la relación entre cada producto y su categoría mediante la referencia correspondiente.

#### Scenario: Asociar un producto a una categoría
- **WHEN** se registra un producto asociado a una categoría existente
- **THEN** el producto queda relacionado con esa categoría.

#### Scenario: Eliminar una categoría asociada a productos
- **WHEN** se intenta eliminar una categoría que tiene productos asociados
- **THEN** la operación de eliminación queda protegida y no se permite borrar esa categoría mientras existan dichas relaciones.
