# Investigación técnica

## Decisión: conservar la interfaz Django existente

**Elección**: Documentar las vistas basadas en `ListView`, `DetailView`,
`CreateView`, `UpdateView` y `DeleteView`, junto con sus rutas y plantillas actuales.

**Justificación**: Facturas y cobros ya tienen páginas de lista, detalle, creación,
actualización y eliminación. La aplicación funcional está basada en templates y no
hay una API de facturación implementada.

**Alternativas consideradas**:

- Crear una API REST: no forma parte del comportamiento existente ni del alcance.
- Crear una interfaz frontend independiente: duplicaría la experiencia funcional
  que ya proporcionan las plantillas Django.

## Decisión: conservar validación de importes

**Elección**: Mantener los formularios que rechazan `total <= 0` en Factura e
`importe <= 0` en Cobro. Los mensajes actuales para ambos son
`El importe no puede ser inferior a 0.00.`

**Justificación**: La regla está implementada en `clean_total()` y `clean_importe()`.
El mensaje literal dice “inferior” aunque la condición también rechaza el cero;
la especificación refleja ambos hechos.

**Alternativas consideradas**:

- Admitir cero porque el modelo usa cero como valor por defecto: contradice la
  validación de ambos formularios.
- Cambiar la redacción del error: sería un cambio de código fuera del alcance.

## Decisión: describir el límite actual de cobros

**Elección**: Documentar el saldo disponible calculado como el total de la Factura
menos la suma de los demás Cobros asociados a esa factura. Al actualizar, la consulta
excluye el cobro actual. Se rechaza el importe si excede dicho saldo.

**Justificación**: `CobroMixin.form_valid()` aplica esa regla en creación y
actualización, y añade el error del saldo al campo `importe`.

**Alternativas consideradas**:

- Tratar el saldo como un estado persistido: no existe un campo de saldo.
- Sumar el cobro actual al límite durante la edición: el mixin lo excluye
  explícitamente.
- Añadir impuestos, vencimientos o métodos de pago: no están respaldados por el
  modelo ni por el flujo existente.

## Decisión: respetar relaciones protegidas

**Elección**: Mantener Factura → Cliente y Cobro → Factura con `PROTECT`. Las
eliminaciones funcionales usan `DeleteMixin`, que atrapa `ProtectedError`, muestra
un error y redirige a la misma ruta.

**Justificación**: Las relaciones impiden eliminar los registros principales cuando
hay dependencias. Cliente también puede tener Pedidos dependientes en la app `core`.

**Alternativas consideradas**:

- Eliminación en cascada o lógica: cambiaría las relaciones y añadiría comportamiento.

## Decisión: usar la suite Django existente

**Elección**: La validación futura utilizará `django.test.TestCase` en
`backend/billing/tests.py` y el comando `python manage.py test billing` desde
`backend/`.

**Justificación**: Es la herramienta nativa del framework; el archivo de pruebas de
Billing actualmente no contiene casos específicos.

**Alternativas consideradas**:

- pytest u otro framework: no están configurados en las dependencias actuales.
- Pruebas exclusivamente manuales: no permiten comprobar regresiones repetibles.

## Observaciones del entorno

- El contenedor declara Python 3.12.
- `requirements.txt` fija Django 5.2.18 e incluye crispy forms y PyMySQL.
- `backend/pitayera_config/settings.py` usa SQLite como configuración por defecto.
- La funcionalidad examinada no necesita migraciones nuevas.
- Todas las vistas de Cliente, Factura y Cobro tienen `login_required`.
- Las listas paginan cinco elementos; los enlaces de cada registro abren la vista
  de actualización. Las rutas de detalle están declaradas y muestran campos, aunque
  las plantillas de lista no enlazan directamente con ellas.
