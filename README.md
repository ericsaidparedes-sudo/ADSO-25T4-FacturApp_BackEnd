# ADSO-25T4-FacturApp_BackEnd

Backend (API REST) del proyecto FacturApp: gestión de **repuestos de refrigeración de Postobón** entregados a empresas contratistas.

Hecho con **Python + Flask + SQLAlchemy + PyMySQL (MySQL)**, siguiendo la estructura enseñada en clase (rutas + modelos).

## Cómo ejecutarlo

```bash
py -m venv .venv
source .venv/Scripts/activate      # en Git Bash
pip install -r requirements.txt
cp .env.example .env               # y poner los datos de MySQL
cd src
flask run --debug
```

La base de datos (`facturapp_25t4`) debe existir en MySQL; las tablas las crea el código.

## Guía de estudio

En la carpeta [`guia/`](guia/) está la explicación de cada clase aplicada a este proyecto.
