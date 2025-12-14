<p align="center">
  <img src="./logodimesaur.png" alt="Dimesaur Logo" width="200"/>
</p>

# Dimesaur
**Sistema de Inteligencia y Rastreo Financiero**

Dimesaur es una aplicación de gestión financiera personal escalable, diseñada para prevenir la extinción del capital mediante un seguimiento y análisis inteligente. Este sistema aprovecha algoritmos avanzados para proporcionar métricas en tiempo real sobre los hábitos de gasto, permitiendo decisiones financieras basadas en datos tanto para individuos como para empresas.

---

## Stack Tecnológico

<p align="center">
  <img src="https://img.shields.io/badge/Django_REST-ff1714?style=for-the-badge&logo=django&logoColor=white" alt="Django REST"/>
  <img src="https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB" alt="React"/>
  <img src="https://img.shields.io/badge/Vite-646CFF?style=for-the-badge&logo=vite&logoColor=white" alt="Vite"/>
  <img src="https://img.shields.io/badge/MySQL-00000F?style=for-the-badge&logo=mysql&logoColor=white" alt="MySQL"/>
  <img src="https://img.shields.io/badge/Axios-5A29E4?style=for-the-badge&logo=axios&logoColor=white" alt="Axios"/>
  <img src="https://img.shields.io/badge/Framer_Motion-0055FF?style=for-the-badge&logo=framer&logoColor=white" alt="Framer Motion"/>
</p>

---

## Visión General de la Arquitectura

La aplicación sigue una arquitectura cliente-servidor desacoplada:

*   **DimesaurBackend**: Una API RESTful robusta construida con Django. Gestiona la persistencia de datos, autenticación y ejecución de lógica de negocio. Los datos se almacenan en una base de datos relacional MySQL (`dimesaur_db`) asegurando integridad y escalabilidad.
*   **DimesaurFrontend**: Una aplicación de página única (SPA) reactiva construida con React y Vite. Proporciona una interfaz de usuario altamente responsiva, utilizando Framer Motion para un diseño de interacción sofisticado y Axios para una comunicación de red eficiente.

## Instalación y Despliegue

### Requisitos Previos

*   Python 3.10+
*   Node.js 18+
*   Servidor MySQL

### Configuración del Backend

1.  Navegar al directorio del backend:
    ```bash
    cd DimesaurBackend
    ```

2.  Crear y activar el entorno virtual:
    ```bash
    python -m venv env
    .\env\Scripts\activate
    ```

3.  Instalar dependencias:
    ```bash
    pip install -r requirements.txt
    ```

4.  Configurar la base de datos:
    Asegúrese de que MySQL esté en ejecución y ejecute el script de configuración o comando de migración para inicializar `dimesaur_db`.
    ```bash
    python create_db.py
    python manage.py migrate
    ```

5.  Iniciar el servidor de desarrollo:
    ```bash
    python manage.py runserver
    ```

### Configuración del Frontend

1.  Navegar al directorio del frontend:
    ```bash
    cd DimesaurFrontend
    ```

2.  Instalar dependencias:
    ```bash
    npm install
    ```

3.  Iniciar el servidor de desarrollo:
    ```bash
    npm run dev
    ```

## Licencia

Todos los derechos reservados. Propiedad intelectual de **EdsonDO**.
