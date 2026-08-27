# Document AI

Aplicación web para automatizar la extracción de información desde documentos PDF utilizando Inteligencia Artificial.

El proyecto nació a partir de una necesidad real: procesar grandes cantidades de documentos PDF y convertir la información relevante en archivos Excel.

La primera versión era un script desarrollado en Python que procesaba los PDFs directamente y generaba los archivos Excel necesarios. Posteriormente, el proyecto evolucionó incorporando un frontend web, un backend mediante API, una base de datos y un sistema de extracción basado en Inteligencia Artificial.

## Funcionalidades

- Carga de documentos PDF desde una interfaz web.
- Selección de los campos que se desean extraer.
- Extracción automática del texto de los documentos.
- Procesamiento mediante Inteligencia Artificial.
- Conversión de información no estructurada en datos estructurados.
- Almacenamiento de los resultados en PostgreSQL.
- Visualización de los documentos procesados.
- Exportación de los datos a Excel.
- API REST para la comunicación entre frontend y backend.

---

# Tecnologías

## Frontend

- React
- Vite
- JavaScript
- HTML
- CSS

## Backend

- Python
- FastAPI
- pdfplumber

## Base de datos

- PostgreSQL
- Psycopg

## Inteligencia Artificial

- Ollama
- Llama 3.2

## Exportación

- Pandas
- OpenPyXL

---

# Arquitectura

```text
┌─────────────────────┐
│       React         │
│      Frontend       │
└──────────┬──────────┘
           │
           │ HTTP
           ▼
┌─────────────────────┐
│      FastAPI        │
│      Backend        │
└──────────┬──────────┘
           │
           ├───────────────┐
           │               │
           ▼               ▼
┌─────────────────┐  ┌─────────────────┐
│    pdfplumber   │  │     Ollama      │
│ Extracción PDF  │  │    Llama 3.2    │
└─────────────────┘  └────────┬────────┘
                              │
                              ▼
                     ┌─────────────────┐
                     │   PostgreSQL    │
                     │   Base de datos │
                     └────────┬────────┘
                              │
                              ▼
                         Excel (.xlsx)