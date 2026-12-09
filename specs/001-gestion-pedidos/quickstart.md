# Quickstart de validación

## Requisitos

- Docker Desktop en ejecución.
- Archivo `.env` creado a partir de `.env.example`.
- Contenedor backend disponible.

## Levantar el entorno

Desde la raíz del repositorio:

```powershell
Copy-Item .env.example .env
docker compose up --build -d
```

## Validación automatizada

Ejecutar la suite Django:

```powershell
docker compose exec backend python manage.py test core
```

La suite debe comprobar:

1. Redirección o rechazo de las vistas para usuarios anónimos.
2. Consulta y paginación de pedidos y detalles.
3. Creación y actualización válidas.
4. Rechazo de fechas anteriores.
5. Rechazo de cantidades cero y negativas.
6. Rechazo de números de pedido duplicados.
7. Rechazo de combinaciones pedido-producto duplicadas.
8. Eliminación permitida de detalles independientes.
9. Bloqueo de pedidos con detalles.
10. Bloqueo de clientes con pedidos.
11. Bloqueo de productos con detalles.

## Validación manual

1. Iniciar sesión en la intranet.
2. Abrir `/pedido_list/` y comprobar el listado paginado.
3. Crear un pedido válido y verificar el mensaje de éxito.
4. Intentar una fecha anterior y verificar el rechazo.
5. Abrir `/detalle_pedido_list/` y crear un detalle válido.
6. Intentar repetir el mismo pedido y producto y verificar el rechazo.
7. Intentar registrar cantidad cero y verificar el rechazo.
8. Actualizar un pedido y un detalle válidos.
9. Intentar eliminar un pedido con detalles y verificar que permanece.
10. Eliminar un detalle independiente y verificar que vuelve a su lista.

## Criterio de finalización

- Todas las vistas relevantes conservan la protección de autenticación.
- Las pruebas cubren los casos principales y límite.
- Las restricciones únicas y `PROTECT` mantienen la integridad.
- No se ha introducido ninguna funcionalidad nueva fuera de la especificación.
