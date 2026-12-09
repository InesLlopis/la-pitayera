# Quickstart de validación

## Requisitos

- Python y las dependencias indicadas en `requirements.txt` instaladas.
- Ejecución desde el directorio `backend/`.
- Para pruebas funcionales de interfaz, disponer de un usuario autenticado y datos
  relacionados de Cliente, Factura y Cobro.

## Validación automatizada

Desde PowerShell, en la raíz del repositorio:

```powershell
Set-Location backend
python manage.py test billing
```

La suite debe cubrir:

1. Acceso autenticado y redirección de usuarios anónimos en las vistas de factura y
   cobro.
2. Listados, paginación y páginas de detalle de ambas entidades.
3. Creación y actualización válidas de Factura y Cobro.
4. Rechazo de total de Factura e importe de Cobro iguales o inferiores a cero.
5. Rechazo de número de factura duplicado y demasiado largo.
6. Rechazo de Cobro que supera el saldo calculado.
7. Exclusión del Cobro actual al validar su actualización.
8. Bloqueo de eliminación de Factura con Cobros y Cliente con Facturas.
9. Eliminación permitida de un Cobro y conservación de su Factura.

## Validación manual

1. Iniciar sesión en la intranet.
2. Abrir `/factura_list/` y comprobar que el listado muestra hasta cinco elementos
   por página.
3. Crear una factura con Cliente existente y total positivo; comprobar el mensaje
   de éxito.
4. Intentar guardar la factura con total cero y con número ya utilizado; comprobar
   que ambos casos no se guardan.
5. Abrir `/cobro_list/` y crear un Cobro asociado a una Factura con saldo disponible.
6. Intentar guardar importe cero y un importe superior al saldo calculado; comprobar
   que el formulario informa del error.
7. Editar el Cobro con un importe válido y confirmar que su importe anterior no
   reduce el saldo usado en la validación.
8. Abrir las páginas de detalle y verificar los campos definidos en
   `contracts/http-routes.md`.
9. Intentar eliminar una Factura con Cobros y un Cliente con Facturas; comprobar el
   mensaje de dependencias y que los registros permanecen.
10. Eliminar un Cobro y comprobar que la Factura sigue disponible.

## Criterio de finalización

- Las validaciones de importe y saldo coinciden con el modelo y los formularios
  existentes.
- Las relaciones protegidas conservan los registros relacionados.
- Las rutas permanecen bajo autenticación y las páginas muestran los datos
  documentados.
- No se introducen estados, vencimientos, impuestos, canales de pago o cálculos
  distintos del saldo validado por el mixin existente.
