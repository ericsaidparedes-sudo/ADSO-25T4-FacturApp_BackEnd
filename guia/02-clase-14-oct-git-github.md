# Clase 2 — 14 de octubre de 2026: Git, GitHub y la estructura base del backend

> Duración: unos 45 minutos de clase.
> Evidencias: GA7-220501096-AA1-EV03, EV04 y EV05. Se cumplen **con el repositorio del backend en GitHub**.

## ¿De qué trata la clase? (en una frase)

El profe crea el **repositorio del backend en GitHub** con una **estructura mínima** (`src/app.py` y `src/models/__init__.py`), lo sube con Git y crea las ramas **develop** y **release** (Git Flow).

---

## 1. Dos formas de copiar el código del profe

1. **Fork** (la más fácil): en GitHub, botón **Fork** → queda una copia del repositorio del profe **en tu cuenta**.
2. **Repositorio propio** (la que mostró en clase):
   - Creas un repositorio **vacío** en tu GitHub.
   - Lo **clonas** a tu computador (`git clone URL`).
   - Copias el código adentro (descargado como zip).
   - Lo subes (`add`, `commit`, `push`).

> ⚠️ Consejo del profe: **cuando descargues código, primero hazlo funcionar** antes de cambiar nada. Luego ve **probando de a poquito**: escribe una línea y pruébala. Si escribes 200 líneas y después pruebas, no vas a saber dónde está el error.

---

## 2. Estructura base del backend (la que hizo el profe)

```
ADSO-25T4-FacturApp_BackEnd/
├── .gitignore        ← lo crea GitHub (plantilla "Python")
├── LICENSE           ← licencia MIT
├── README.md
└── src/
    ├── __init__.py
    ├── app.py        ← punto de entrada (al principio solo un "Hola mundo")
    └── models/
        └── __init__.py
```

- `src/` = **source** (el código fuente).
- `models/` = aquí van los **modelos** (la conexión con la base de datos).
- Más adelante se agregan las **rutas** (donde llegan las peticiones y va la lógica de negocio).
- `__init__.py` le dice a Python que esa carpeta es un **paquete** (un módulo que se puede importar).

---

## 3. Comandos de Git que usó (en Git Bash)

```bash
git clone https://github.com/USUARIO/ADSO-25T4-FacturApp_BackEnd.git   # descargar el repo
cd ADSO-25T4-FacturApp_BackEnd
git status                                    # ver qué archivos cambiaron (en verde = nuevos)
git add .                                     # preparar TODOS los cambios
git commit -m "estructura base del proyecto"  # guardar los cambios con un mensaje
git push origin main                          # subirlos a GitHub (rama main)

# Git Flow: crear las ramas develop y release
git checkout -b develop       # crea la rama develop y se cambia a ella
git push origin develop       # la sube a GitHub
git checkout -b release
git push origin release
```

### ¿Qué es Git Flow?
Es una forma de organizar las **ramas** (branches):
- **main**: el código estable, el que está en producción.
- **develop**: donde se va desarrollando.
- **release**: donde se prepara una versión para publicar.
- (Más adelante se crean las ramas **feature** para cada funcionalidad.)

### Pull request vs. push
- **push**: subes el código directamente. Se usa cuando tienes control total del repositorio.
- **pull request**: **pides** que alguien revise tu cambio antes de unirlo al código principal. Así se trabaja en los equipos reales.

---

## 4. Lo que hay que entregar (evidencias EV03, EV04 y EV05)

1. **El link de tu repositorio del backend en GitHub.** Debe ser **público**.
2. **Un pantallazo** donde se vean las ramas **main, develop y release**.
3. Que el repositorio tenga al menos la **estructura básica**: `src/`, `src/models/`, los `__init__.py` y `app.py`.

> 📌 Desde ahora **el profe solo recibe el código por GitHub** (ya no acepta archivos zip).

---

## 5. Avisos importantes de la clase

- Para la siguiente semana hay que tener instalados **Python** y **MySQL** (o XAMPP).
- **El backend se sustenta.** El profe dijo: "en aproximadamente un mes vamos a tener un backend básico, suficiente para pedir la sustentación". Las sustentaciones van **desde mediados de noviembre hasta el 2 de diciembre**, más o menos.
- Forma de trabajo: el profe explica, tú lo haces en paralelo y llegas a la siguiente clase **con dudas**.
- **Git Bash** es una consola tipo Linux. También existe **GitHub Desktop** (gráfico), pero el profe recomienda aprender los comandos, porque en los servidores no hay interfaz gráfica.

---

## 6. ¿Cómo queda en MI proyecto?

- Mi repositorio del front: `ericsaidparedes-sudo/ADSO-25T4-FacturApp`
- Mi repositorio del back: **https://github.com/ericsaidparedes-sudo/ADSO-25T4-FacturApp_BackEnd** (en mi computador: `C:\Users\erics\proyectos\ADSO-25T4-FacturApp_BackEnd`).
- Pendiente para la evidencia: crear las ramas **develop** y **release** y tomar el pantallazo.
