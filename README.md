# 🎓 Sistema de Registro de Estudiantes

Un sistema de escritorio moderno desarrollado en Python para gestionar el registro, visualización y estadísticas de estudiantes. Cuenta con una interfaz gráfica estilizada (CustomTkinter) y base de datos local (SQLite).

## ✨ Características Principales

*   👥 **Gestión de Estudiantes**: Registro, edición y eliminación de datos de estudiantes.
*   📊 **Dashboard y Estadísticas**: Visualización de datos estadísticos del alumnado.
*   📄 **Exportación a PDF**: Capacidad de generar expedientes de los estudiantes en formato PDF.
*   💾 **Copias de Seguridad**: Función integrada para respaldar la base de datos fácilmente al escritorio.
*   🎨 **Interfaz Moderna**: Soporte para Modo Claro y Modo Oscuro, con un diseño intuitivo (CustomTkinter).
*   🗄️ **Base de Datos Local**: Almacenamiento rápido y seguro utilizando SQLite (`database.db`).

## 🛠️ Tecnologías Utilizadas

*   **Lenguaje**: Python 3.x
*   **Interfaz Gráfica**: CustomTkinter / Tkinter
*   **Base de Datos**: SQLite
*   **Empaquetado**: PyInstaller (para generar ejecutables `.exe`)

## 🔐 Acceso al Sistema

Al iniciar la aplicación, se te pedirá una contraseña de seguridad para acceder.
*   **Contraseña por defecto:** `1234`
*(Nota: El sistema no requiere nombre de usuario, solo la contraseña de seguridad).*

## 🚀 Instalación y Uso (Desarrollo)

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/TU_USUARIO/SistemaEstudiantes.git
   ```
2. **Activar un entorno virtual (opcional pero recomendado):**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
3. **Instalar dependencias necesarias:**
   *(Asegúrate de instalar customtkinter y otros módulos usados)*
   ```bash
   pip install customtkinter
   ```
4. **Ejecutar la aplicación:**
   ```bash
   python main.py
   ```

## 📦 Ejecutable / Instalador
Para usuarios finales, dirígete a la sección de **Releases** de este repositorio para descargar la versión más reciente del instalador `.exe`.
