# Tutoriza - Plataforma Profesional de Asesorías

Una plataforma web moderna para gestionar asesorías académicas, construida con Flask y MySQL.

## Características

- **Diseño Invertido**: Formulario de registro a la izquierda y login a la derecha
- **Autenticación Segura**: Sistema de login/registro con hash de contraseñas
- **Gestión de Asesorías**: Solicitar, ver y gestionar asesorías académicas
- **Dashboard Interactivo**: Panel de control con estadísticas y acciones rápidas
- **Diseño Responsivo**: Optimizado para dispositivos móviles y desktop
- **Interfaz Moderna**: UI limpia y profesional con animaciones suaves

## Tecnologías Utilizadas

- **Backend**: Flask (Python)
- **Base de Datos**: MySQL
- **Frontend**: HTML5, CSS3, JavaScript
- **Seguridad**: bcrypt para hash de contraseñas
- **Fuentes**: Google Fonts (Inter)

## Instalación

### Prerrequisitos

- Python 3.7+
- MySQL 5.7+
- pip (gestor de paquetes de Python)

### Pasos de Instalación

1. **Clonar el repositorio**
   ```bash
   git clone <url-del-repositorio>
   cd Certificacion
   ```

2. **Crear entorno virtual**
   ```bash
   python -m venv venv
   
   # En Windows
   venv\Scripts\activate
   
   # En macOS/Linux
   source venv/bin/activate
   ```

3. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configurar base de datos**
   
   a. Crear la base de datos MySQL:
   ```sql
   mysql -u root -p < database_schema.sql
   ```
   
   b. Configurar variables de entorno (opcional):
   Crear un archivo `.env` en la raíz del proyecto:
   ```env
   MYSQL_HOST=localhost
   MYSQL_PORT=3306
   MYSQL_USER=root
   MYSQL_PASSWORD=tu_contraseña
   MYSQL_DB=tutoriza
   ```

5. **Ejecutar la aplicación**
   ```bash
   python app.py
   ```

6. **Acceder a la aplicación**
   Abrir el navegador en: `http://localhost:5000`

## Estructura del Proyecto

```
Certificacion/
├── app.py                          # Aplicación principal Flask
├── requirements.txt                # Dependencias de Python
├── database_schema.sql             # Esquema de base de datos
├── README.md                       # Este archivo
└── base/
    ├── __init__.py
    ├── config/
    │   └── mysqlconnection.py      # Configuración de MySQL
    ├── controllers/
    │   ├── asesorias.py           # Controlador de asesorías
    │   └── usuario.py             # Controlador de usuarios
    ├── models/
    │   ├── asesorias_models.py    # Modelo de asesorías
    │   └── usuarios_models.py     # Modelo de usuarios
    ├── static/
    │   └── CSS/
    │       └── style.css          # Estilos CSS
    └── templates/
        ├── index.html             # Página principal (login/registro)
        ├── dashboard.html         # Dashboard principal
        └── asesorias.html         # Página de gestión de asesorías
```

## Funcionalidades

### Página Principal (`/`)
- Formulario de registro (izquierda) con validación
- Formulario de login (derecha)
- Validación de contraseñas en tiempo real
- Mensajes de error y éxito

### Dashboard (`/dashboard`)
- Estadísticas de asesorías
- Acciones rápidas
- Asesorías recientes
- Navegación principal

### Gestión de Asesorías (`/asesorias`)
- Formulario para solicitar nuevas asesorías
- Lista de asesorías existentes
- Estados de asesorías (pendiente, confirmada, cancelada)
- Filtros y búsqueda

## Características de Seguridad

- Hash de contraseñas con bcrypt
- Validación de datos en servidor y cliente
- Protección contra inyección SQL
- Sesiones seguras
- Validación de email y campos requeridos

## Personalización

### Cambiar Colores
Editar las variables CSS en `base/static/CSS/style.css`:
```css
:root {
    --primary-color: #3b82f6;
    --success-color: #10b981;
    --danger-color: #ef4444;
}
```

### Agregar Nuevas Funcionalidades
1. Crear nuevos modelos en `base/models/`
2. Agregar controladores en `base/controllers/`
3. Crear templates en `base/templates/`
4. Actualizar rutas en `app.py`

## Solución de Problemas

### Error de Conexión a MySQL
- Verificar que MySQL esté ejecutándose
- Comprobar credenciales en `mysqlconnection.py`
- Asegurar que la base de datos `tutoriza` existe

### Error de Módulos
- Activar el entorno virtual
- Ejecutar `pip install -r requirements.txt`

### Problemas de CSS
- Limpiar caché del navegador
- Verificar que los archivos estáticos se sirven correctamente

## Contribuir

1. Fork el proyecto
2. Crear una rama para tu feature (`git checkout -b feature/nueva-funcionalidad`)
3. Commit tus cambios (`git commit -am 'Agregar nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Crear un Pull Request

## Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## Contacto

Para preguntas o soporte, contactar a través de los issues del repositorio.
