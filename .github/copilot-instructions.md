# Repository guide

## Project overview

La Pitayera es una aplicación web desarrollada con Django y Python.

- El frontend funcional utiliza templates de Django.
- La aplicación gestiona productos, categorías, inventario, pedidos, clientes, facturas y cobros.
- La base de datos de despliegue es MariaDB.
- La configuración local puede utilizar SQLite, según los ajustes del proyecto.

Antes de proponer cambios, consulta el código existente y comprueba cómo está implementada cada funcionalidad.

## Build, lint, and test

El proyecto utiliza Django y Python.

- Ejecutar los comandos de Django desde el directorio que contiene `manage.py`.
- Utilizar `python manage.py check` para comprobar la configuración del proyecto.
- Utilizar `python manage.py test` para ejecutar las pruebas disponibles.
- No asumir que existen pruebas, scripts de lint o herramientas adicionales sin comprobarlo previamente.
- No introducir dependencias nuevas sin justificar su necesidad.

## Architecture

- Respetar la estructura de aplicaciones Django existente.
- Mantener la separación entre modelos, formularios, vistas, rutas y templates.
- Consultar los modelos antes de documentar relaciones, restricciones o reglas de negocio.
- Respetar las relaciones y restricciones de integridad definidas en el código.
- No inventar funcionalidades, comportamientos ni reglas de negocio.
- No modificar la arquitectura existente sin una justificación expresa.

## Repository conventions

- Mantener la documentación del proyecto en español.
- Utilizar `.env.example` como referencia para la configuración local, si está disponible.
- No incluir archivos `.env`, contraseñas, tokens ni credenciales en Git.
- Mantener la documentación actualizada cuando se modifique el comportamiento de la aplicación.
- Respetar las convenciones de estilo y organización ya utilizadas en el proyecto.

## Specification workflow

Esta práctica utiliza dos herramientas de especificación:

### OpenSpec

Se utiliza para documentar:

- Catálogo de productos y categorías.
- Gestión de inventario.

Los cambios se organizan mediante propuestas, especificaciones, diseños y tareas. Los cambios completados se archivan siguiendo la estructura de OpenSpec.

### GitHub Spec Kit

Se utiliza para documentar:

- Gestión de pedidos y detalles.
- Facturación y cobros.

Se utilizan especificaciones, planes, investigación, modelos de datos, contratos, listas de comprobación y tareas.

La Constitución de Spec Kit establece los principios que deben respetar las especificaciones.

## Rules for this practice

- Las cuatro especificaciones deben reflejar el código real de La Pitayera.
- No inventar funcionalidades ni reglas de negocio.
- Los documentos de planificación y tareas representan propuestas de trabajo futuro.
- Esta práctica tiene un alcance exclusivamente documental.
- No ejecutar las tareas generadas.
- No implementar funcionalidades ni modificar el código de la aplicación como parte de esta práctica.