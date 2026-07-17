```markdown
# Sistema de Gestión de Tareas - Arquitectura Hexagonal

Este proyecto es un sistema básico de gestión de tareas desarrollado en Python aplicando los principios de la **Arquitectura Hexagonal (Puertos y Adaptadores)**. Permite registrar, consultar y cambiar el estado de las tareas, manteniendo el núcleo de la aplicación totalmente aislado de las tecnologías externas.

## Estructura del Proyecto

El código está organizado en capas estrictas:
*   **domain/**: Entidades del dominio y reglas de negocio puras.
*   **application/**: Casos de uso o servicios de la aplicación.
*   **ports/**: Interfaces que definen los puertos de entrada y salida del núcleo.
*   **adapters/**: Implementaciones tecnológicas concretas (Adaptadores de entrada como la interfaz web/consola, y de salida como la persistencia en memoria/base de datos).

## Requisitos Previos
*   Tener instalado [Python 3.x](https://www.python.org/).
*   (Opcional pero recomendado) Entorno virtual configurado.

## Instrucciones de Instalación

1. Clonar el repositorio en su máquina local:
   ```bash
   git clone <URL_DEL_REPOSITORIO>
   cd Hexagonal-Tarea1