
# Design

## Context

La Pitayera es una aplicación web desarrollada con Django y Python. La gestión del inventario forma parte de la aplicación y utiliza templates Django para su interfaz.

Las entidades `TipoMovimiento` y `MovimientoInventario` pertenecen a la aplicación `core`. La documentación debe respetar sus relaciones y restricciones actuales.

La motivación y el alcance se describen en `proposal.md`. Los comportamientos que deben documentarse están definidos en `specs/gestion-inventario/spec.md`.

## Goals / Non-Goals

**Goals:**

- Documentar la organización actual de las funcionalidades de inventario.
- Mantener la coherencia con los modelos, vistas y rutas existentes.
- Reflejar las relaciones entre los tipos de movimiento y los movimientos registrados.
- Facilitar el mantenimiento futuro de la documentación.

**Non-Goals:**

- Modificar los modelos de Django.
- Cambiar las vistas, rutas o templates existentes.
- Alterar el funcionamiento del inventario.
- Introducir nuevas reglas de negocio.
- Modificar la estructura de la base de datos.
- Incorporar nuevas dependencias.

## Decisions

### Mantener los modelos existentes

Se utilizarán `TipoMovimiento` y `MovimientoInventario` como referencia para documentar las entidades del inventario.

**Alternativa considerada:** crear nuevas entidades para representar los movimientos. Se descarta porque las entidades correspondientes ya existen en el proyecto.

### Respetar las relaciones existentes

La documentación reflejará las relaciones definidas actualmente entre los movimientos y sus tipos, sin introducir relaciones adicionales.

**Alternativa considerada:** modificar el modelo de relaciones. Se descarta porque queda fuera del alcance de esta documentación.

### Mantener la arquitectura Django

Se tomarán como referencia las vistas, rutas y templates Django existentes para describir la gestión del inventario.

**Alternativa considerada:** introducir una API independiente o un nuevo frontend. Se descarta porque no corresponde a la arquitectura actual del proyecto ni al objetivo de esta documentación.

### No introducir reglas de negocio no verificadas

No se presupondrán cálculos automáticos de existencias, validaciones de cantidades ni comportamientos específicos de entradas y salidas que no estén confirmados en el código.

**Alternativa considerada:** definir reglas adicionales para el control de stock. Se descarta porque supondría inventar comportamientos no documentados en la aplicación.

## Risks / Trade-offs

- **Riesgo:** que la documentación quede desactualizada si cambian las funcionalidades. → **Mitigación:** revisar las especificaciones cuando se modifiquen los modelos o comportamientos del inventario.
- **Riesgo:** documentar comportamientos que no coincidan con el código. → **Mitigación:** contrastar los requisitos con los modelos, vistas y rutas existentes.
- **Limitación:** la documentación no introduce mejoras funcionales. → **Mitigación:** separar las funcionalidades existentes de las posibles propuestas futuras.

## Migration Plan

No se requiere migración ni despliegue de la aplicación, ya que este cambio consiste exclusivamente en documentación.

Los archivos de OpenSpec se incorporarán al control de versiones mediante Git.

No se necesita un procedimiento de rollback funcional. Si fuera necesario revertir la documentación, se podrán recuperar los archivos mediante el historial de Git.
