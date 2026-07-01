# TechSolutions Pet API — Portal de Gestión de Mascotas

## 📝 Descripción del Proyecto
Este proyecto consiste en el desarrollo de una solución técnica completa compuesta por una **API REST** moderna y una aplicación web (**Frontend**) semántica. La finalidad del sistema es permitir a la empresa *TechSolutions* gestionar de manera centralizada un catálogo estructurado de mascotas.

La aplicación implementa de forma nativa una arquitectura cliente-servidor mediante la ejecución de operaciones **CRUD completas** (Create, Read, Update, Delete) sobre una base de datos relacional local.

---

## 🛠️ Tecnologías Utilizadas

### Backend
* **Python**: Lenguaje de programación principal.
* **FastAPI**: Framework de alto rendimiento para el desarrollo de los endpoints de la API.
* **SQLModel / SQLAlchemy**: ORM para interactuar con la base de datos de manera orientada a objetos.
* **SQLite**: Motor de base de datos embebido y relacional (`pets.db`).

### Frontend
* **HTML5 Semántico**: Estructuración del portal utilizando etiquetas con significado estructural (`<header>`, `<main>`, `<section>`, `<form>`, `<footer>`).
* **CSS3**: Maquetación estandarizada, limpia y con enfoque adaptativo.
* **JavaScript Vanilla (Fetch API)**: Lógica interna asíncrona nativa para el consumo de los recursos de la API sin dependencias externas bloqueantes.

---

## 📂 Arquitectura del Software
El backend ha sido diseñado siguiendo los principios de la **Arquitectura Limpia (Clean Architecture)** distribuida en capas modulares independientes:

1. **Domain**: Contiene los modelos puros del negocio (`Pet`), las excepciones de negocio (`PetAgeNotValid`) y la interfaz del contrato abstracto (`PetRepository`).
2. **Application**: Aloja de forma aislada los casos de uso específicos del sistema (`CreatePet`, `GetAllPets`, `GetPetById`, `UpdatePet`, `DeletePet`).
3. **Infrastructure**: Implementa la persistencia física en la base de datos relacional (`repository.py`) y expone los controladores de las rutas HTTP (`api.py`).

---

## 🚀 Instalación y Configuración Local

### 1. Requisitos Previos
Asegúrate de disponer de Python instalado en tu entorno de desarrollo.

### 2. Configuración del Entorno Virtual
Para desplegar las dependencias de forma aislada e independiente:
```bash
# Crear entorno virtual
python -m venv venv

# Activar entorno virtual (Windows)
.\venv\Scripts\Activate.ps1
```

### 3. Instalación de Librerías
Instala las dependencias requeridas del proyecto ejecutando:
```bash
python -m pip install -r requirements.txt
```

### 4. Lanzamiento de la API (Servidor Backend)
Inicia el servidor local de desarrollo de Uvicorn con recarga automática:
```bash
python -m uvicorn main:app --reload
```
*El backend quedará escuchando en la dirección: ["http://127.0.0.1:8000/docs"]

### 5. Despliegue del Frontend
Abre el archivo `frontend/index.html` mediante un servidor local como la extensión **Live Server** de Visual Studio

---

## 📋 Documentación de Endpoints Principales
* **`POST /pets`**: Registra una nueva mascota. Requiere body JSON (`name`, `species`, `age`).
* **`GET /pets`**: Devuelve la colección completa de mascotas almacenadas.
* **`GET /pets/{id}`**: Extrae la información detallada de una mascota por su ID.
* **`PUT /pets/{id}`**: Modifica los atributos de un registro existente.
* **`DELETE /pets/{id}`**: Elimina de manera permanente un registro por su ID. 

# 📅 Planificación del Proyecto

## Historias de Usuario (User Stories) 🐾

### HU1: Registrar una mascota
* **Como:** Cuidador o dueño de mascotas.
* **Quiero:** Poder registrar una nueva mascota introduciendo su nombre, especie y edad.
* **Para:** Tenerla clasificada correctamente en el sistema.
* **Criterio de aceptación:** El sistema debe validar que la edad sea un dato válido y guardar la especie (ej. Perro, Gato) en la base de datos.

---

### HU2: Listar todas las mascotas
* **Como:** Administrador de la aplicación.
* **Quiero:** Ver una lista con todas las mascotas registradas reflejando su nombre, especie y edad.
* **Para:** Tener un control visual de todos los animales guardados.
* **Criterio de aceptación:** Si el servidor backend está caído o apagado, la interfaz debe mostrar un mensaje en rojo indicando: *"No se pudo conectar con el servidor backend"*.

---

### HU3: Eliminar una mascota
* **Como:** Usuario.
* **Quiero:** Poder borrar una mascota del sistema mediante su ID.
* **Para:** Quitarla del panel cuando ya no requiera seguimiento.

---

## 🗂️ Gestión del Backlog (Kanban)

El ciclo de vida de estas historias de usuario (Product Backlog y Sprint Backlog) se gestiona de forma interactiva y visual a través de **GitHub Projects** en nuestro repositorio principal.

