# Contrato HTTP de facturas y cobros

Este contrato documenta las rutas de interfaz web ya declaradas por la aplicación.
No describe una API REST. Las rutas requieren usuario autenticado; las peticiones
anónimas redirigen al login configurado.

## Facturas

| Operación | Ruta | Métodos | Resultado visible |
|---|---|---|---|
| Lista | `/factura_list/` | GET | Lista de hasta cinco facturas por página |
| Detalle | `/factura_detail/<pk>/` | GET | Cliente, número, fecha, concepto e importe |
| Crear | `/factura_create/` | GET, POST | Formulario; POST válido crea y redirige a actualización |
| Actualizar | `/factura_update/<pk>/` | GET, POST | Formulario; POST válido guarda y redirige a actualización |
| Eliminar | `/factura_delete/<pk>/` | GET, POST | GET muestra confirmación; POST borra o muestra bloqueo protegido |

El formulario expone cliente, número de factura, concepto, fecha y total. El total
igual o inferior a cero se rechaza con `El importe no puede ser inferior a 0.00.`
El número duplicado se rechaza por unicidad.

## Cobros

| Operación | Ruta | Métodos | Resultado visible |
|---|---|---|---|
| Lista | `/cobro_list/` | GET | Lista de hasta cinco cobros por página |
| Detalle | `/cobro_detail/<pk>/` | GET | Cliente, factura, fecha e importe |
| Crear | `/cobro_create/` | GET, POST | Formulario; POST válido crea y redirige a actualización |
| Actualizar | `/cobro_update/<pk>/` | GET, POST | Formulario; POST válido guarda y redirige a actualización |
| Eliminar | `/cobro_delete/<pk>/` | GET, POST | GET muestra confirmación; POST borra y vuelve a la lista |

El formulario expone factura, fecha e importe. Los importes `<= 0` se rechazan.
Si el importe supera `factura.total - suma(otros cobros)`, el campo importe presenta
un error con el saldo pendiente. En edición, la suma excluye el cobro actual.

## Dependencias

- `/cliente_delete/<pk>/` está fuera del CRUD principal de esta especificación, pero
  su eliminación puede bloquearse por Facturas asociadas.
- Las operaciones de borrado gestionadas con el mixin común muestran el error
  `Existen dependencias para el objeto ...` y redirigen a la ruta de borrado.
- Una Factura no se elimina mientras tenga Cobros porque la relación está protegida.
