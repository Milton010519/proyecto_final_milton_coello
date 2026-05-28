# Proyecto Final - Análisis de Ventas con Pandas y SQLite

Este proyecto realiza un análisis de ventas utilizando dos fuentes de datos: un archivo CSV y una base de datos SQLite. La información es procesada mediante Pandas y visualizada con Matplotlib, Bokeh y PyWalker/PyGWalker.

## Estructura del proyecto

```text
proyecto_final_milton_coello/
├── datasets/
│   ├── ventas.csv
│   └── dataset_final.csv
├── notebooks/
│   └── analisis_ventas.ipynb
├── scripts/
├── sql/
│   ├── base_datos.sql
│   └── tienda_ventas.db
├── visualizaciones/
│   ├── ventas_por_categoria_matplotlib.png
│   └── ventas_por_mes_bokeh.html
└── README.md
```
## Tecnologías utilizadas

- Python
- Jupyter Lab
- Pandas
- SQLite
- Matplotlib
- Bokeh
- PyWalker / PyGWalker

## Descripción general

El proyecto genera un dataset inicial de ventas en formato CSV y una base de datos SQLite con información de productos. Posteriormente, ambas fuentes se integran mediante Pandas utilizando la columna `producto_id`.

A partir del dataset final se calcula la columna `total_venta`, que representa el valor total de cada venta realizada. Finalmente, se construyen visualizaciones para interpretar las ventas por categoría y por mes.

## Archivos principales

- `datasets/ventas.csv`: dataset inicial con 500 registros de ventas.
- `datasets/dataset_final.csv`: dataset final integrado a partir del CSV y la base de datos.
- `sql/base_datos.sql`: script SQL para replicar la tabla de productos.
- `sql/tienda_ventas.db`: base de datos SQLite generada.
- `notebooks/analisis_ventas.ipynb`: notebook principal del proyecto.
- `visualizaciones/ventas_por_categoria_matplotlib.png`: gráfico estático generado con Matplotlib.
- `visualizaciones/ventas_por_mes_bokeh.html`: gráfico interactivo generado con Bokeh.

## Visualizaciones

Se utilizaron tres herramientas de visualización:

- **Matplotlib:** se utilizó para generar un gráfico estático de ventas totales por categoría.
- **Bokeh:** se utilizó para generar un gráfico interactivo de ventas totales por mes.
- **PyWalker / PyGWalker:** se utilizó para explorar el dataset final de manera interactiva dentro del notebook.

## Cómo ejecutar el proyecto

1. Abrir el proyecto en Jupyter Lab.
2. Ingresar a la carpeta `notebooks`.
3. Abrir el archivo `analisis_ventas.ipynb`.
4. Ejecutar las celdas en orden.
5. Verificar que se generen los archivos en las carpetas `datasets`, `sql` y `visualizaciones`.

## Resultado esperado

Al ejecutar el notebook se obtiene un dataset final llamado `dataset_final.csv`, que integra las ventas con la información de productos. Además, se generan visualizaciones que permiten analizar el comportamiento de las ventas según categoría, mes y exploración interactiva con PyWalker/PyGWalker.