# Modelo de datos: Facturas y cobros

## Cliente

Representa la persona asociada a una o más facturas.

| Campo | Tipo | Restricción relevante |
|---|---|---|
| nombre | Texto, máximo 256 caracteres | obligatorio |
| apellidos | Texto, máximo 512 caracteres | obligatorio |
| nif | Texto, máximo 20 caracteres | único |
| email | Email | único |

El borrado del Cliente está protegido si hay Facturas asociadas. Los Pedidos del
dominio `core` también lo referencian con protección; esa dependencia es externa al
alcance directo de esta funcionalidad.

## Factura

Representa una factura asociada a un Cliente.

| Campo | Tipo | Restricción relevante |
|---|---|---|
| cliente | Relación con Cliente | obligatoria; `PROTECT` |
| n_factura | Texto, máximo 20 caracteres | único |
| concepto | Texto | obligatorio |
| fecha | Fecha | valor predeterminado: fecha actual |
| total | Decimal(10,2) | predeterminado 0; el formulario rechaza `<= 0` |

Una Factura puede tener cero o más Cobros. No puede borrarse mientras haya Cobros
que la referencien.

## Cobro

Representa un registro de importe asociado a una Factura.

| Campo | Tipo | Restricción relevante |
|---|---|---|
| factura | Relación con Factura | obligatoria; `PROTECT` |
| fecha | Fecha | valor predeterminado: fecha actual |
| importe | Decimal(10,2) | predeterminado 0; el formulario rechaza `<= 0` |

## Relaciones

```text
Cliente 1 ── 0..* Factura
Factura 1 ── 0..* Cobro
```

No se define un estado de Factura/Cobro ni un saldo persistido. El valor disponible
para validar un Cobro se calcula durante la validación del formulario:

```text
saldo_disponible = factura.total - suma(otros cobros de esa factura)
```

Al actualizar un Cobro, el conjunto de cobros sumados excluye ese mismo registro.
Si el importe introducido supera el saldo disponible, el formulario lo rechaza.

## Validaciones reflejadas

- `Factura.n_factura`: único, máximo veinte caracteres.
- `Factura.total`: diez dígitos totales y dos decimales; el formulario acepta solo
  importes estrictamente positivos.
- `Cobro.importe`: diez dígitos totales y dos decimales; el formulario acepta solo
  importes estrictamente positivos.
- `Cobro.importe`: además no puede exceder el saldo calculado para su factura.
- `Factura.cliente` y `Cobro.factura`: referencias existentes protegidas frente a
  eliminación.
- No hay validadores de fecha, campo de vencimiento, impuestos ni método de pago en
  estas entidades y formularios.
