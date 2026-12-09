
# Design

## Context

La Pitayera es una aplicación web desarrollada con Django y Python. La gestión del catálogo se encuentra integrada en la aplicación y utiliza templates Django para la interfaz.

Los modelos `Categoria` y `Producto` pertenecen a la aplicación `core`. Los productos mantienen una relación con las categorías y el SKU está definido como un campo único.

La propuesta y los requisitos funcionales están descritos en `proposal.md` y en `specs/catalogo-productos/spec.md`.

## Goals / Non-Goals

**Goals:**

- Documentar la organización actual de la gestión de productos y categorías.
- Mantener la coherencia con los modelos y las vistas existentes.
- Reflejar las restricciones de integridad de los datos.
- Proporcionar una referencia técnica para futuras tareas de mantenimiento.

**Non-Goals:**

- Modificar los modelos de Django.
- Cambiar las vistas, rutas o templates existentes.
- Añadir nuevas funcionalidades al catálogo.
- Modificar la estructura de la base de datos.
- Incorporar nuevas dependencias.

## Decisions

### Mantener los modelos existentes

Se utilizarán los modelos `Categoria` y `Producto` de la aplicación `core` como referencia para documentar el catálogo.

**Alternativa considerada:** crear nuevos modelos para representar el catálogo. Se descarta porque las entidades ya existen en el proyecto.

### Mantener la relación entre productos y categorías

Se conservará la relación existente entre los productos y sus categorías, respetando la protección frente a la eliminación de categorías que tengan productos asociados.

**Alternativa considerada:** permitir eliminar categorías aunque existan productos relacionados. Se descarta porque no respeta la restricción de integridad existente.

### Respetar la unicidad del SKU

Se mantendrá la restricción de unicidad del SKU definida en el modelo de producto.

**Alternativa considerada:** permitir SKU duplicados. Se descarta porque contradice la estructura actual del modelo.

### Mantener la interfaz Django existente

La documentación tendrá en cuenta las vistas y los templates Django que ya proporcionan las operaciones de gestión del catálogo.

**Alternativa considerada:** introducir una API independiente o un nuevo frontend. Se descarta porque queda fuera del alcance de esta documentación.

## Risks / Trade-offs

- **Riesgo:** que la documentación deje de coincidir con el código si las funcionalidades cambian en el futuro. → **Mitigación:** actualizar las especificaciones cuando se modifiquen los modelos o comportamientos del catálogo.
- **Riesgo:** documentar comportamientos que no estén implementados. → **Mitigación:** contrastar los requisitos con los modelos, vistas y rutas existentes.
- **Limitación:** esta documentación no introduce mejoras funcionales ni modifica la aplicación. → **Mitigación:** mantener diferenciados los requisitos documentados y las futuras propuestas de desarrollo.

## Migration Plan

No se requiere migración ni despliegue de la aplicación, ya que este cambio consiste exclusivamente en documentación.

Los archivos de OpenSpec se incorporarán al control de versiones mediante Git.

No se requiere procedimiento de rollback funcional. Si fuera necesario revertir la documentación, se podrán recuperar los archivos mediante el historial de Git.
