# Sistema de Gestión de Tareas - Arquitectura Hexagonal

Este proyecto es un sistema básico de gestión de tareas desarrollado en Python aplicando los principios de la **Arquitectura Hexagonal (Puertos y Adaptadores)**.

## Estructura del Proyecto

El código está organizado en capas estrictas:

- **domain/**: Entidades del dominio y reglas de negocio puras.
- **application/**: Casos de uso o servicios de la aplicación.
- **ports/**: Interfaces que definen los puertos de entrada y salida del núcleo.
- **adapters/**: Implementaciones tecnológicas concretas.

## Requisitos Previos

- Tener instalado Python 3.x.
- Entorno virtual (opcional).

## Instalación

1. Clonar el repositorio.
2. Crear un entorno virtual.
3. Activarlo.
4. Instalar Flask.
5. Ejecutar:

```bash
python app.py
```

## Funcionalidades

- Registrar tareas.
- Consultar tareas.
- Editar tareas.
- Eliminar tareas.
- Cambiar el estado entre Pendiente y Completada.

## Arquitectura

- Domain
- Application
- Ports
- Adapters
