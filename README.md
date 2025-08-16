# API de Catálogos

Una aplicación FastAPI con PostgreSQL para gestión de catálogos.

## Requisitos

- Docker
- Docker Compose

## Instalación y Ejecución

1. **Clonar el repositorio** (si aplica)

2. **Ejecutar con Docker Compose:**

   ```bash
   docker-compose up --build
   ```

3. **Acceder a la aplicación:**
   - API: http://localhost:8000
   - Documentación automática: http://localhost:8000/docs
   - Documentación alternativa: http://localhost:8000/redoc

## Servicios

- **FastAPI**: Puerto 8000
- **PostgreSQL**: Puerto 5432
  - Base de datos: `catalogos_db`
  - Usuario: `catalogos_user`
  - Contraseña: `catalogos_password`

## Endpoints Disponibles

### Básicos

- `GET /`: Mensaje de bienvenida
- `GET /health`: Verificación de estado de la aplicación

### Productos

- `GET /products/`: Obtener todos los productos (con paginación: ?skip=0&limit=100)
- `POST /products/`: Crear un nuevo producto
- `GET /products/{product_id}`: Obtener un producto específico
- `PUT /products/{product_id}`: Actualizar un producto
- `DELETE /products/{product_id}`: Eliminar un producto
- `GET /products/category/{category}`: Obtener productos por categoría

### Ejemplo de Producto

```json
{
  "name": "Laptop Gaming",
  "category": "Electrónicos",
  "price": 1299.99,
  "stock": 10,
  "description": "Laptop para gaming de alto rendimiento",
  "features": ["Intel i7", "16GB RAM", "RTX 3060"],
  "images": ["laptop1.jpg", "laptop2.jpg"]
}
```

## Desarrollo

Para desarrollo local, puedes ejecutar:

```bash
# Construir las imágenes
docker-compose build

# Ejecutar en modo desarrollo (con hot reload)
docker-compose up

# Ejecutar en segundo plano
docker-compose up -d

# Detener los servicios
docker-compose down

# Detener y eliminar volúmenes
docker-compose down -v
```

## Estructura del Proyecto

```
back_inka/
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
├── README.md
└── app/
    ├── __init__.py
    ├── main.py
    ├── database.py
    ├── models.py
    └── crud.py
```
