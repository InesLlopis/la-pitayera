# Contrato de rutas web

Este contrato describe la interfaz funcional ya expuesta por Django. No es una API
REST ni introduce endpoints nuevos.

## Acceso

Todas las rutas de pedidos y detalles requieren autenticación de sesión.
Una petición anónima se redirige al mecanismo de login configurado por el proyecto.

## Pedidos

| Operación | Ruta | Método | Resultado |
|---|---|---|---|
| Listar | `/pedido_list/` | GET | Lista paginada de cinco pedidos por página |
| Consultar | `/pedido_detail/<pk>/` | GET | Datos de un pedido |
| Crear | `/pedido_create/` | GET, POST | Formulario y creación válida |
| Actualizar | `/pedido_update/<pk>/` | GET, POST | Formulario y actualización válida |
| Eliminar | `/pedido_delete/<pk>/` | GET, POST | Confirmación o bloqueo protegido |

### Campos del pedido

- cliente
- n_pedido
- fecha
- total

### Resultados esperados

- Creación válida: mensaje de éxito y redirección al formulario de actualización.
- Actualización válida: mensaje de éxito y permanencia en el formulario actualizado.
- Fecha anterior: formulario sin persistencia y mensaje de validación.
- Número repetido: rechazo por unicidad.
- Eliminación con detalles: bloqueo, mensaje de error y redirección a la página
  solicitada sin borrar el pedido.

## Detalles de pedido

| Operación | Ruta | Método | Resultado |
|---|---|---|---|
| Listar | `/detalle_pedido_list/` | GET | Lista paginada de cinco detalles por página |
| Consultar | `/detalle_pedido_detail/<pk>/` | GET | Datos de un detalle |
| Crear | `/detalle_pedido_create/` | GET, POST | Formulario y creación válida |
| Actualizar | `/detalle_pedido_update/<pk>/` | GET, POST | Formulario y actualización válida |
| Eliminar | `/detalle_pedido_delete/<pk>/` | GET, POST | Confirmación o eliminación permitida |

### Campos del detalle

- pedido
- producto
- cantidad
- precio_unitario

### Resultados esperados

- Creación válida: mensaje de éxito y redirección al formulario de actualización.
- Actualización válida: mensaje de éxito y permanencia en el formulario actualizado.
- Cantidad cero o negativa: rechazo sin persistencia.
- Combinación pedido-producto repetida: rechazo por unicidad.
- Eliminación sin dependencias: eliminación y retorno a la lista de detalles.

## Protección de relaciones relacionadas

Las rutas de Cliente y Producto reutilizan el mismo mecanismo de eliminación
protegida:

- `/cliente_delete/<pk>/` bloquea la eliminación de un cliente con pedidos.
- `/producto_delete/<pk>/` bloquea la eliminación de un producto con detalles.

El usuario recibe un mensaje de error y el registro protegido permanece almacenado.
